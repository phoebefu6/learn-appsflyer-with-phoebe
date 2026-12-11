"""Builder session 3: audit the in-app events against Kettle & Co's event plan and AppsFlyer's documented rules."""
from _common import header, con, show
header("b3 - event plan audit")
PLAN = ["af_complete_registration", "af_start_trial", "af_add_to_cart", "af_initiated_checkout", "af_purchase", "af_subscribe", "reorder_tapped", "brew_timer_started"]
c = con()
c.execute("CREATE TEMP TABLE plan AS SELECT unnest(?) AS event_name", [PLAN])
show(c, """SELECT e.event_name, count(*) AS row_count, CASE WHEN p.event_name IS NULL THEN 'NOT IN PLAN' ELSE 'in plan' END AS plan_status,
                  max(length(e.event_name)) AS name_length
           FROM in_app_events e LEFT JOIN plan p USING (event_name) GROUP BY 1, 3 ORDER BY 2 DESC""", "1. Event names against the plan (documented limit: 100 characters)")
show(c, """SELECT event_name, count(*) AS row_count,
                  count(*) FILTER (WHERE json_extract_string(event_value, '$.af_revenue') IS NULL) AS no_af_revenue,
                  count(*) FILTER (WHERE json_extract_string(event_value, '$.af_revenue') IS NOT NULL AND json_extract_string(event_value, '$.af_currency') IS NULL) AS revenue_without_af_currency,
                  count(*) FILTER (WHERE json_extract_string(event_value, '$.af_order_id') IS NULL) AS no_af_order_id
           FROM in_app_events WHERE event_name IN ('af_purchase', 'af_subscribe') GROUP BY 1 ORDER BY 1""", "2. Revenue events: the three parameters the contract demands")
show(c, """SELECT event_revenue_currency, count(*) AS row_count, sum(CAST(event_revenue AS DECIMAL(18,2))) AS sum_event_revenue,
                  sum(CAST(event_revenue_gbp AS DECIMAL(18,2))) AS sum_event_revenue_gbp
           FROM in_app_events WHERE event_revenue <> '' GROUP BY 1 ORDER BY 1""", "3. What the missing af_currency turned into (documented default: USD)")
show(c, """SELECT country_code, count(*) AS usd_rows, min(CAST(event_revenue AS DECIMAL(18,2))) AS smallest, max(CAST(event_revenue AS DECIMAL(18,2))) AS largest
           FROM in_app_events WHERE event_revenue_currency = 'USD' GROUP BY 1 ORDER BY 1""", "4. The USD rows by country: Kettle sells in GBP and JPY only")
show(c, """WITH o AS (SELECT json_extract_string(event_value, '$.af_order_id') AS order_id, event_source FROM in_app_events WHERE event_name IN ('af_purchase','af_subscribe'))
           SELECT count(*) AS order_rows, count(DISTINCT order_id) AS distinct_orders, count(*) - count(DISTINCT order_id) AS duplicate_rows,
                  count(*) FILTER (WHERE event_source = 'S2S') AS s2s_rows FROM o""", "5. One order, one row? (S2S events are never deduplicated)")
show(c, """SELECT event_name, count(*) AS row_count, count(*) FILTER (WHERE customer_user_id = '') AS without_cuid
           FROM in_app_events GROUP BY 1 ORDER BY 2 DESC""", "6. customer_user_id coverage by event (events before it is set do not carry it)")
show(c, "SELECT count(*) AS install_rows, count(*) FILTER (WHERE customer_user_id <> '') AS with_cuid FROM installs WHERE event_name = 'install'", "7. And on the install rows")

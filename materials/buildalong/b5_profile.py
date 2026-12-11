"""Builder session 5: load the two constructed reports and profile them before trusting a single metric."""
from _common import header, con, show
header("b5 - load and profile the installs and in-app events reports")
c = con()
show(c, """SELECT 'installs' AS report, count(*) AS row_count, min(install_time) AS first_time, max(install_time) AS last_time FROM installs
           UNION ALL SELECT 'in_app_events', count(*), min(event_time), max(event_time) FROM in_app_events""", "1. Size and time span of each file")
show(c, """SELECT count(*) AS row_count, count(DISTINCT appsflyer_id) AS distinct_appsflyer_id, count(DISTINCT appsflyer_id || '|' || install_time) AS distinct_id_and_time,
                  count(*) FILTER (WHERE media_source = '') AS empty_media_source, count(*) FILTER (WHERE customer_user_id = '') AS empty_cuid FROM installs""", "2. Keys and empties in installs")
show(c, "SELECT CASE WHEN media_source = '' THEN '(empty = organic)' ELSE media_source END AS media_source, count(*) AS row_count FROM installs GROUP BY 1 ORDER BY 2 DESC", "3. media_source values (the empty string is organic)")
show(c, "SELECT platform, country_code, count(*) AS row_count FROM installs GROUP BY 1, 2 ORDER BY 1, 2", "4. Platform by country")
show(c, "SELECT event_source, count(*) AS row_count FROM in_app_events GROUP BY 1 ORDER BY 1", "5. Where events came from")
show(c, "SELECT event_revenue_currency AS currency, count(*) AS revenue_rows FROM in_app_events WHERE event_revenue <> '' GROUP BY 1 ORDER BY 1", "6. Currencies on revenue rows")
show(c, """SELECT count(*) AS event_rows, count(*) FILTER (WHERE CAST(event_time AS TIMESTAMP) < CAST(install_time AS TIMESTAMP)) AS event_before_install
           FROM in_app_events""", "7. A sanity check that should print zero")
print("\n-- 8. The same field, two spellings (raw data field dictionary)")
for a, b in [("appsflyer_id", "AppsFlyer ID"), ("install_time", "Install time"), ("event_time", "Event time"), ("media_source", "Media source"),
             ("event_revenue", "Event revenue"), ("event_revenue_currency", "Event revenue currency"), ("customer_user_id", "Customer user ID")]:
    print("%-24s %s" % (a, b))

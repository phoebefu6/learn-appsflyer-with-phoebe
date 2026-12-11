"""Builder session 6: reconcile installs and events. Every count here is one the bench prints in Stage 1."""
from _common import header, con, show
header("b6 - reconciling installs and events")
c = con()
show(c, "SELECT count(*) - count(DISTINCT appsflyer_id || '|' || install_time) AS duplicate_install_rows FROM installs", "1. Duplicate install rows (same appsflyer_id and install_time)")
show(c, """WITH o AS (SELECT json_extract_string(event_value, '$.af_order_id') AS order_id FROM in_app_events WHERE event_value LIKE '%af_order_id%')
           SELECT count(*) - count(DISTINCT order_id) AS duplicate_order_rows FROM o""", "2. Duplicate purchase rows (same af_order_id)")
show(c, "SELECT event_revenue_currency, country_code, count(*) AS row_count FROM in_app_events WHERE event_revenue <> '' GROUP BY 1, 2 ORDER BY 1, 2", "3. Revenue rows by currency and country (USD = no af_currency was sent)")
show(c, """SELECT count(*) FILTER (WHERE CAST(event_time AS TIMESTAMP) < CAST(install_time AS TIMESTAMP)) AS events_before_install,
                  count(*) FILTER (WHERE CAST(event_time AS TIMESTAMP) < CAST(install_time AS TIMESTAMP) - INTERVAL 1 HOUR) AS still_before_after_shifting_installs_to_utc
           FROM in_app_events""", "4. Time zone: installs are in the app time zone (UTC+1), events in UTC")
show(c, """WITH d AS (SELECT DISTINCT appsflyer_id, install_time FROM installs)
           SELECT count(*) FILTER (WHERE CAST(CAST(install_time AS TIMESTAMP) AS DATE) <> CAST(CAST(install_time AS TIMESTAMP) - INTERVAL 1 HOUR AS DATE)) AS install_rows_changing_day FROM d""",
     "5. Install-day drift once installs move to UTC")
show(c, "SELECT count(*) AS reinstall_rows FROM installs WHERE event_name = 'reinstall'", "6. Reinstall rows loaded into the installs table")
show(c, """WITH u AS (SELECT DISTINCT appsflyer_id, install_time, platform, install_app_store, device_download_time FROM installs WHERE event_name = 'install'),
                s AS (SELECT sum(CAST(downloads AS INTEGER)) AS store_downloads FROM store_downloads)
           SELECT s.store_downloads, count(*) AS appsflyer_installs, s.store_downloads - count(*) AS gap,
                  count(*) FILTER (WHERE install_app_store <> '') AS out_of_store,
                  count(*) FILTER (WHERE install_app_store = '' AND CAST(device_download_time AS TIMESTAMP) + INTERVAL 1 HOUR < TIMESTAMP '2026-08-01 00:00:00') AS downloaded_before_window
           FROM u, s GROUP BY s.store_downloads""", "7. Store console against AppsFlyer (the store dates downloads by London local day; device_download_time is UTC)")
r = c.execute("""WITH u AS (SELECT DISTINCT appsflyer_id, install_time, install_app_store, device_download_time FROM installs WHERE event_name = 'install')
                 SELECT (SELECT sum(CAST(downloads AS INTEGER)) FROM store_downloads) AS s, count(*) AS a, count(*) FILTER (WHERE install_app_store <> '') AS oos,
                        count(*) FILTER (WHERE install_app_store = '' AND CAST(device_download_time AS TIMESTAMP) + INTERVAL 1 HOUR < TIMESTAMP '2026-08-01 00:00:00') AS before,
                        (SELECT count(*) FROM installs WHERE event_name = 'reinstall') AS rein FROM u""").fetchone()
s, a, oos, before, rein = r
print("\n-- 8. The split: store downloads %d - never opened (residual) %d - reinstalls %d + downloaded before the window %d + out of store %d = %d AppsFlyer installs"
      % (s, s - (a - oos - before) - rein, rein, before, oos, a))
show(c, """SELECT event_name, count(*) AS row_count FROM in_app_events
           WHERE event_name NOT IN ('af_complete_registration','af_start_trial','af_add_to_cart','af_initiated_checkout','af_purchase','af_subscribe','reorder_tapped','brew_timer_started')
           GROUP BY 1""", "9. Event-plan conformance: names that are not in the plan")
show(c, "SELECT count(*) AS purchase_rows_without_af_revenue FROM in_app_events WHERE event_name = 'af_purchase' AND event_revenue = ''", "10. Purchases that carried af_price and no af_revenue")

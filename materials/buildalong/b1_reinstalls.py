"""Builder session 1: why the re-attribution window hides repeat installs. Local DuckDB on the constructed rows."""
from _common import header, con, show
header("b1 - install rows, reinstall rows and the 90-day re-attribution window")
c = con()
show(c, "SELECT event_name, count(*) AS row_count FROM installs GROUP BY 1 ORDER BY 1", "1. What kinds of rows are in the installs table")
show(c, """SELECT platform, count(*) AS reinstall_rows, count(customer_user_id) FILTER (WHERE customer_user_id <> '') AS with_cuid
           FROM installs WHERE event_name = 'reinstall' GROUP BY 1 ORDER BY 1""", "2. Reinstall rows carry a customer_user_id (the app set it before start)")
c.execute("""CREATE TEMP TABLE linked AS
  WITH first_seen AS (SELECT customer_user_id, min(appsflyer_id) AS original_id, min(CAST(install_time AS TIMESTAMP)) AS original_install
                      FROM in_app_events WHERE customer_user_id <> '' GROUP BY 1)
  SELECT r.appsflyer_id AS reinstall_id, f.original_id, f.original_install, CAST(r.install_time AS TIMESTAMP) AS reinstall_time,
         date_diff('day', f.original_install, CAST(r.install_time AS TIMESTAMP)) AS days_after
  FROM installs r JOIN first_seen f USING (customer_user_id) WHERE r.event_name = 'reinstall'""")
show(c, "SELECT count(*) AS reinstalls_linked, min(days_after) AS min_days, max(days_after) AS max_days, count(*) FILTER (WHERE days_after <= 90) AS inside_90_days FROM linked",
     "3. Each reinstall linked to its first install through the customer_user_id on the events")
show(c, "SELECT reinstall_id, original_id, original_install, reinstall_time, days_after FROM linked ORDER BY reinstall_time LIMIT 3", "4. Three of them")
show(c, """SELECT count(*) AS all_rows, count(*) FILTER (WHERE event_name = 'install') AS install_rows,
                  count(DISTINCT appsflyer_id || install_time) FILTER (WHERE event_name = 'install') AS distinct_installs FROM installs""",
     "5. What a naive count(*) would call installs")

"""Builder session 7: click-to-install time by media source, from the raw rows. The flag rule is ours
(two benchmarks AppsFlyer publishes plus one threshold of our own); it is not Protect360."""
from _common import header, con, show
header("b7 - click-to-install time distributions")
c = con()
c.execute("""CREATE TEMP TABLE ctit AS
  SELECT DISTINCT appsflyer_id, media_source, attributed_touch_type,
         date_diff('second', CAST(attributed_touch_time AS TIMESTAMP), CAST(install_time AS TIMESTAMP)) AS ctit_s
  FROM installs WHERE event_name = 'install' AND media_source <> ''""")
show(c, """SELECT media_source, count(*) AS installs, count(*) FILTER (WHERE attributed_touch_type = 'click') AS click_installs,
                  round(100.0 * count(*) FILTER (WHERE attributed_touch_type = 'click' AND ctit_s <= 10) / count(*) FILTER (WHERE attributed_touch_type = 'click'), 1) AS pct_10s_or_less,
                  round(100.0 * count(*) FILTER (WHERE attributed_touch_type = 'click' AND ctit_s > 3600) / count(*) FILTER (WHERE attributed_touch_type = 'click'), 1) AS pct_over_60_min,
                  round(100.0 * count(*) FILTER (WHERE attributed_touch_type = 'click' AND ctit_s > 18000) / count(*) FILTER (WHERE attributed_touch_type = 'click'), 1) AS pct_over_5_h
           FROM ctit GROUP BY 1 ORDER BY 2 DESC""", "1. Share of click installs by time from click to first launch")
show(c, """WITH k AS (SELECT media_source, sum(CAST(clicks AS BIGINT)) AS clicks FROM cost GROUP BY 1), i AS (SELECT media_source, count(*) AS installs FROM ctit GROUP BY 1)
           SELECT i.media_source, i.installs, k.clicks, round(100.0 * i.installs / k.clicks, 2) AS installs_per_100_clicks
           FROM i JOIN k USING (media_source) ORDER BY 4""", "2. Installs per 100 clicks (AppsFlyer: normal conversion rates are between 0.5% and 35%)")
show(c, """SELECT media_source,
                  count(*) FILTER (WHERE ctit_s <= 10) AS s_0_10, count(*) FILTER (WHERE ctit_s > 10 AND ctit_s <= 60) AS s_11_60,
                  count(*) FILTER (WHERE ctit_s > 60 AND ctit_s <= 600) AS min_1_10, count(*) FILTER (WHERE ctit_s > 600 AND ctit_s <= 3600) AS min_10_60,
                  count(*) FILTER (WHERE ctit_s > 3600 AND ctit_s <= 86400) AS h_1_24, count(*) FILTER (WHERE ctit_s > 86400) AS over_1_day
           FROM ctit WHERE attributed_touch_type = 'click' GROUP BY 1 ORDER BY 1""", "3. The distribution itself, in six buckets")
show(c, """WITH s AS (SELECT media_source, 100.0 * count(*) FILTER (WHERE ctit_s <= 10) / count(*) AS short_share, 100.0 * count(*) FILTER (WHERE ctit_s > 3600) / count(*) AS long_share
                      FROM ctit WHERE attributed_touch_type = 'click' GROUP BY 1),
                k AS (SELECT c.media_source, 100.0 * (SELECT count(*) FROM ctit i WHERE i.media_source = c.media_source) / sum(CAST(c.clicks AS BIGINT)) AS cvr FROM cost c GROUP BY 1)
           SELECT s.media_source, CASE WHEN s.long_share > 50 AND k.cvr < 0.5 THEN 'click-flooding shape' WHEN s.short_share >= 20 THEN 'hijack-style spike' ELSE '-' END AS flag
           FROM s LEFT JOIN k USING (media_source) ORDER BY 1""", "4. Our flag rule")

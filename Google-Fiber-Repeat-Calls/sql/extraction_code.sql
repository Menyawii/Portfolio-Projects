-- first contacts plus day 1-7 repeat counts, one row per date, market and problem type
SELECT *
-- market_1 is one anonymised city
FROM `Google_Fiber.market_1`

-- market_2 has the same columns, so its rows stack underneath
UNION ALL
SELECT *
FROM `Google_Fiber.market_2`

-- market_3 completes the union
UNION ALL
SELECT *
FROM `Google_Fiber.market_3`

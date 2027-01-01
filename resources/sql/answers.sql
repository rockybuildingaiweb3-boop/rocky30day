-- Q01
SELECT transfer_id, amount_cents FROM lab_book
WHERE status = 'posted' ORDER BY transfer_id;

-- Q02
SELECT status, COUNT(*) AS n, SUM(amount_cents) AS cents
FROM lab_book GROUP BY status ORDER BY status;

-- Q03
SELECT booked_day, COUNT(*) AS n, SUM(amount_cents) AS cents
FROM lab_book WHERE status = 'posted'
GROUP BY booked_day HAVING COUNT(*) >= 2 ORDER BY booked_day;

-- Q04
SELECT transfer_id, COUNT(*) AS n
FROM lab_report GROUP BY transfer_id HAVING COUNT(*) > 1 ORDER BY transfer_id;

-- Q05
-- Diagnostic only. The repeated transfer inflates the sum on purpose.
WITH posted AS (
    SELECT transfer_id, amount_cents FROM lab_book WHERE status = 'posted'
), expanded AS (
    SELECT b.transfer_id, b.amount_cents
    FROM posted b LEFT JOIN lab_report r ON b.transfer_id = r.transfer_id
)
SELECT (SELECT COUNT(*) FROM posted) AS original_rows,
       (SELECT SUM(amount_cents) FROM posted) AS original_cents,
       COUNT(*) AS joined_rows, SUM(amount_cents) AS inflated_cents
FROM expanded;

-- Q06
SELECT b.transfer_id FROM lab_book b
WHERE b.status = 'posted'
  AND NOT EXISTS (SELECT 1 FROM lab_report r WHERE r.transfer_id = b.transfer_id)
ORDER BY b.transfer_id;

-- Q07
SELECT DISTINCT r.transfer_id FROM lab_report r
WHERE NOT EXISTS (
    SELECT 1 FROM lab_book b WHERE b.status = 'posted' AND b.transfer_id = r.transfer_id
)
ORDER BY r.transfer_id;

-- Q08
-- Use the union of keys so neither side disappears. Compare amounts only for one row.
WITH b AS (
    SELECT transfer_id, amount_cents FROM lab_book WHERE status = 'posted'
), r AS (
    SELECT transfer_id, COUNT(*) AS n, MIN(amount_cents) AS cents
    FROM lab_report GROUP BY transfer_id
), ids AS (
    SELECT transfer_id FROM b UNION SELECT transfer_id FROM r
), compared AS (
    SELECT ids.transfer_id,
           CASE WHEN b.transfer_id IS NULL THEN 'report_only'
                WHEN r.transfer_id IS NULL THEN 'book_only'
                WHEN r.n > 1 THEN 'duplicate'
                WHEN b.amount_cents <> r.cents THEN 'mismatch'
                ELSE 'ok' END AS result
    FROM ids LEFT JOIN b ON ids.transfer_id = b.transfer_id
             LEFT JOIN r ON ids.transfer_id = r.transfer_id
)
SELECT transfer_id, result FROM compared WHERE result <> 'ok' ORDER BY transfer_id;

-- Q09
WITH daily AS (
    SELECT booked_day, SUM(amount_cents) AS cents FROM lab_book
    WHERE status = 'posted' GROUP BY booked_day
)
SELECT booked_day, cents, cents - LAG(cents) OVER (ORDER BY booked_day) AS change_cents
FROM daily ORDER BY booked_day;

-- Q10
WITH ranked AS (
    SELECT booked_day, transfer_id, amount_cents,
           ROW_NUMBER() OVER (PARTITION BY booked_day ORDER BY amount_cents DESC, transfer_id) AS position_no
    FROM lab_book WHERE status = 'posted'
)
SELECT booked_day, transfer_id, amount_cents FROM ranked WHERE position_no = 1 ORDER BY booked_day;

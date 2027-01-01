-- PostgreSQL practice session only. Run the entire file in one fresh connection.
-- Temp tables are created before the transaction so the starting state can be read afterwards.
CREATE TEMP TABLE lesson_account (
    id VARCHAR(8) PRIMARY KEY, balance_cents BIGINT NOT NULL CHECK (balance_cents >= 0)
);
CREATE TEMP TABLE lesson_leg (
    request_id VARCHAR(8), account_id VARCHAR(8) REFERENCES lesson_account(id),
    delta_cents BIGINT NOT NULL, PRIMARY KEY (request_id, account_id)
);
INSERT INTO lesson_account VALUES ('A',10000),('B',3000);

BEGIN;
UPDATE lesson_account SET balance_cents = balance_cents - 2500 WHERE id = 'A';
INSERT INTO lesson_leg VALUES ('R1','A',-2500);
SELECT * FROM lesson_account ORDER BY id; -- 7500, 3000 inside the transaction
ROLLBACK;
SELECT * FROM lesson_account ORDER BY id; -- 10000, 3000
SELECT COUNT(*) FROM lesson_leg; -- 0

BEGIN;
UPDATE lesson_account SET balance_cents = balance_cents - 2500 WHERE id = 'A';
UPDATE lesson_account SET balance_cents = balance_cents + 2500 WHERE id = 'B';
INSERT INTO lesson_leg VALUES ('R1','A',-2500),('R1','B',2500);
COMMIT;
SELECT * FROM lesson_account ORDER BY id; -- 7500, 5500
SELECT COUNT(*), SUM(delta_cents) FROM lesson_leg; -- 2, 0

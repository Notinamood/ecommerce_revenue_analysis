BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "top_customers_by_spending" (
	"CustomerID"	INT,
	"Total_Spent"	
);
INSERT INTO "top_customers_by_spending" VALUES (14911,84980.89);
INSERT INTO "top_customers_by_spending" VALUES (13089,36347.88);
INSERT INTO "top_customers_by_spending" VALUES (14096,36019.84);
INSERT INTO "top_customers_by_spending" VALUES (17841,32224.59);
INSERT INTO "top_customers_by_spending" VALUES (14298,24387.53);
INSERT INTO "top_customers_by_spending" VALUES (12748,20519.88);
INSERT INTO "top_customers_by_spending" VALUES (14156,18276.11);
INSERT INTO "top_customers_by_spending" VALUES (13081,17925.53);
INSERT INTO "top_customers_by_spending" VALUES (15311,17712.96);
INSERT INTO "top_customers_by_spending" VALUES (14088,15700.62);
COMMIT;

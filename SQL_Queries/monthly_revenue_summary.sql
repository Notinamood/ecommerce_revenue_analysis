BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "monthly_revenue_summary" (
	"Year"	INT,
	"Month"	INT,
	"Total_Revenue"	
);
INSERT INTO "monthly_revenue_summary" VALUES (2010,12,284122.15);
INSERT INTO "monthly_revenue_summary" VALUES (2011,1,232767.98);
INSERT INTO "monthly_revenue_summary" VALUES (2011,2,219192.88);
INSERT INTO "monthly_revenue_summary" VALUES (2011,3,285458.42);
INSERT INTO "monthly_revenue_summary" VALUES (2011,4,242420.681);
INSERT INTO "monthly_revenue_summary" VALUES (2011,5,324899.44);
INSERT INTO "monthly_revenue_summary" VALUES (2011,6,290158.85);
INSERT INTO "monthly_revenue_summary" VALUES (2011,7,289068.991);
INSERT INTO "monthly_revenue_summary" VALUES (2011,8,305233.84);
INSERT INTO "monthly_revenue_summary" VALUES (2011,9,480898.852);
INSERT INTO "monthly_revenue_summary" VALUES (2011,10,524843.47);
INSERT INTO "monthly_revenue_summary" VALUES (2011,11,642984.88);
INSERT INTO "monthly_revenue_summary" VALUES (2011,12,177425.75);
COMMIT;

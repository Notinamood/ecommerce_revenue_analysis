BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "Revenue_by_Quarter" (
	"Quarter"	INT,
	"Total_Revenue"	
);
INSERT INTO "Revenue_by_Quarter" VALUES (1,737419.28);
INSERT INTO "Revenue_by_Quarter" VALUES (2,857478.971);
INSERT INTO "Revenue_by_Quarter" VALUES (3,1075201.683);
INSERT INTO "Revenue_by_Quarter" VALUES (4,1629376.25);
COMMIT;

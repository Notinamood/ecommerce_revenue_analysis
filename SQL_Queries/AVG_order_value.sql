BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "AVG_order_value" (
	"Total_Orders"	,
	"Total_Revenue"	,
	"Average_Order_Value"	
);
INSERT INTO "AVG_order_value" VALUES (16826,4299476.184,255.525744918578);
COMMIT;

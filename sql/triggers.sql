DELIMITER $$
CREATE DEFINER=`root`@`localhost` TRIGGER `update_bill_after_payment` AFTER INSERT ON `payments` FOR EACH ROW BEGIN
    UPDATE bills
    SET paid_amount = (
        SELECT COALESCE(SUM(amount), 0)
        FROM payments
        WHERE bill_id = NEW.bill_id
    ),
    payment_status = CASE
        WHEN (
            SELECT COALESCE(SUM(amount), 0)
            FROM payments
            WHERE bill_id = NEW.bill_id
        ) >= total_amount THEN 'Paid'
        WHEN (
            SELECT COALESCE(SUM(amount), 0)
            FROM payments
            WHERE bill_id = NEW.bill_id
        ) > 0 THEN 'Partial'
        ELSE 'Unpaid'
    END
    WHERE bill_id = NEW.bill_id;
END$$
DELIMITER;
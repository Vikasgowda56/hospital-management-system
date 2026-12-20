DELIMITER $$
CREATE DEFINER=`root`@`localhost` PROCEDURE `GetPatientAppointments`(
    IN p_patient_id INT
)
BEGIN
    SELECT
        p.name AS patient_name,
        d.name AS doctor_name,
        d.specialization,
        a.appointment_date,
        a.appointment_time,
        a.status
    FROM appointments a
    JOIN patients p
        ON a.patient_id = p.patient_id
    JOIN doctors d
        ON a.doctor_id = d.doctor_id
    WHERE p.patient_id = p_patient_id;
END$$
DELIMITER;

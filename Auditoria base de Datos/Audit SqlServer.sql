-- 1. Control de accesos
SELECT name, type_desc
FROM sys.server_principals
WHERE type IN ('S','U');

-- 2. Auditoría de eventos
SELECT *
FROM sys.server_audits;

-- 3. Cifrado de bases de datos
SELECT name, is_encrypted
FROM sys.databases;

-- 4. Backups
SELECT database_name, backup_finish_date
FROM msdb.dbo.backupset;
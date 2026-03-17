-- 1. Control de accesos: listado de usuarios
SELECT user, host
FROM mysql.user;

-- 2. Segregación de funciones: privilegios globales
SELECT user, host, Select_priv, Insert_priv, Update_priv, Delete_priv,
       Create_priv, Drop_priv, Grant_priv, Super_priv
FROM mysql.user;

-- 3. Segregación de funciones: privilegios por base de datos
SELECT user, host, db
FROM mysql.db;

-- 4. Segregación de funciones: privilegios por tabla
SELECT *
FROM mysql.tables_priv;

-- 5. Autenticación
SELECT user, host, plugin
FROM mysql.user;

-- 6. Auditoría y logging
SHOW VARIABLES LIKE '%log%';
SHOW VARIABLES LIKE 'general_log';
SHOW VARIABLES LIKE 'log_error';
SHOW VARIABLES LIKE 'log_bin';

-- 7. Cifrado
SELECT schema_name, default_encryption
FROM information_schema.schemata;

SHOW VARIABLES LIKE 'require_secure_transport';
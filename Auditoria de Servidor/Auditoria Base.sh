#!/bin/bash

echo "=================================================="
echo "AUDITORIA DE SERVIDORES - RECOLECCION DE EVIDENCIA"
echo "=================================================="

echo ""
echo "########## TEMA 1: CONFIGURACION DEL SISTEMA OPERATIVO Y SERVICIOS ##########"

echo ""
echo "[1] Servicios activos"
systemctl list-units --type=service --state=running

echo ""
echo "[2] Puertos abiertos"
ss -tuln

echo ""
echo "[3] Version del sistema operativo"
cat /etc/os-release

echo ""
echo "[4] Parametros criticos del kernel"
sysctl -a | grep -E "ip_forward|accept_redirects|send_redirects"

echo ""
echo "########## TEMA 2: AUTENTICACION, AUTORIZACION Y CONTROL DE ACCESOS ##########"

echo ""
echo "[5] Usuarios del sistema"
cut -d: -f1 /etc/passwd

echo ""
echo "[6] Usuarios con privilegios sudo"
getent group sudo

echo ""
echo "[7] Configuracion SSH"
sudo grep -E "PermitRootLogin|PasswordAuthentication" /etc/ssh/sshd_config

echo ""
echo "[8] Permisos de archivos criticos"
ls -l /etc/passwd /etc/shadow

echo ""
echo "########## TEMA 3: GESTION DE PARCHES Y ACTUALIZACIONES ##########"

echo ""
echo "[9] Actualizar lista de paquetes"
sudo apt update

echo ""
echo "[10] Paquetes pendientes de actualizacion"
apt list --upgradable

echo ""
echo "[11] Historial de actualizaciones"
cat /var/log/apt/history.log

echo ""
echo "[12] Version de servicio critico (Apache)"
apache2 -v

echo ""
echo "########## TEMA 4: REGISTROS Y MONITOREO DE EVENTOS ##########"

echo ""
echo "[13] Eventos de autenticacion"
sudo cat /var/log/auth.log

echo ""
echo "[14] Intentos de login fallidos"
sudo grep "Failed password" /var/log/auth.log

echo ""
echo "[15] Monitoreo en tiempo real de syslog"
sudo tail -f /var/log/syslog

echo ""
echo "[16] Estado del servicio de logs"
systemctl status rsyslog

echo ""
echo "########## TEMA 5: PROTECCION CONTRA AMENAZAS INTERNAS Y EXTERNAS ##########"

echo ""
echo "[17] Estado del firewall"
sudo ufw status verbose

echo ""
echo "[18] Reglas activas de firewall"
sudo iptables -L -n

echo ""
echo "[19] Estado de Fail2Ban"
sudo fail2ban-client status

echo ""
echo "[20] Reglas de auditoria auditd"
sudo auditctl -l

echo ""
echo "================ FIN DE LA AUDITORIA ================"
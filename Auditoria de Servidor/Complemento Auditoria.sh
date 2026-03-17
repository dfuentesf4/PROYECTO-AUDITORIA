#!/bin/bash

echo "=================================================="
echo "AUDITORIA DE SERVIDORES - RECOLECCION DE EVIDENCIA"
echo "=================================================="

echo ""
echo "########## TEMA 1: CONFIGURACION DEL SISTEMA OPERATIVO Y SERVICIOS ##########"
systemctl list-units --type=service --state=running
ss -tuln
cat /etc/os-release
sysctl -a | grep -E "ip_forward|accept_redirects|send_redirects"

echo ""
echo "########## TEMA 2: AUTENTICACION, AUTORIZACION Y CONTROL DE ACCESOS ##########"
cut -d: -f1 /etc/passwd
getent group sudo
sudo grep -E "PermitRootLogin|PasswordAuthentication" /etc/ssh/sshd_config
ls -l /etc/passwd /etc/shadow

echo ""
echo "########## TEMA 3: GESTION DE PARCHES Y ACTUALIZACIONES ##########"
sudo apt update
apt list --upgradable
cat /var/log/apt/history.log
apache2 -v

echo ""
echo "########## TEMA 4: REGISTROS Y MONITOREO DE EVENTOS ##########"
sudo cat /var/log/auth.log
sudo grep "Failed password" /var/log/auth.log
sudo tail -n 50 /var/log/syslog
systemctl status rsyslog

echo ""
echo "########## TEMA 5: PROTECCION CONTRA AMENAZAS INTERNAS Y EXTERNAS ##########"
sudo ufw status verbose
sudo iptables -L -n
sudo fail2ban-client status
sudo auditctl -l

echo ""
echo "================ FIN ================"
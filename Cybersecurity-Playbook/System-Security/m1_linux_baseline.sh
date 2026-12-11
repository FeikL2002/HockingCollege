#!/bin/bash
# m1_linux_baseline.sh - Milestone 1 access baseline for feik-linux (run as ec2-user with sudo)
sudo groupadd m1readers; sudo groupadd m1operators
sudo useradd -m -G m1readers m1reader
sudo useradd -m -G m1readers,m1operators m1operator
sudo useradd -m m1retired
sudo mkdir -p /srv/courselab/published /srv/courselab/working
echo "Team notice" | sudo tee /srv/courselab/published/notice.txt
sudo chown -R root:m1readers /srv/courselab/published
sudo chmod 2750 /srv/courselab/published; sudo chmod 640 /srv/courselab/published/notice.txt
sudo chown root:m1operators /srv/courselab/working; sudo chmod 2770 /srv/courselab/working
sudo usermod -L -e 1 -s /sbin/nologin m1retired
id; hostname; date; ls -ld /srv/courselab/published /srv/courselab/working; id m1reader; id m1operator

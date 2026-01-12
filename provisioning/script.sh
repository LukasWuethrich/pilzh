# install INFLUX DB v2

sudo apt update && sudo apt upgrade -y

# add InfluxData GPG keys
curl --silent --location -O https://repos.influxdata.com/influxdata-archive.key
gpg --show-keys --with-fingerprint --with-colons ./influxdata-archive.key 2>&1 | grep -q '^fpr:\+24C975CBA61A024EE1B631787C3D57159FC2F927:$' \
&& cat influxdata-archive.key | gpg --dearmor | sudo tee /etc/apt/keyrings/influxdata-archive.gpg > /dev/null

# add repository
echo 'deb [signed-by=/etc/apt/keyrings/influxdata-archive.gpg] https://repos.influxdata.com/debian stable main'  sudo tee /etc/apt/sources.list.d/influxdata.list

# update and install
sudo apt update
sudo apt install influxdb2 -y

# start service
sudo systemctl enable --now influxdb

# setup influxdb
influx setup


# clone project
git clone github.com /home/dietpi
cd /home/dietpi/pilzh
uv venv
uv sync

# copy pilzh.service to subfolder of systemd
cp ./pilzh.servie sudo nano /etc/systemd/system/pilzh.service

# reload systemd configuration, enable on booting and start service
sudo systemctl daemon-reload
sudo systemctl enable pilzh.service
sudo systemctl start pilzh.service




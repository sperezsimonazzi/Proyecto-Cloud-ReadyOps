# Cloud-Ready Ops

Cloud-Ready Ops is a practical AWS project developed to deploy a basic cloud infrastructure with networking, a web server and a private database.

The objective is to separate public and private resources inside a VPC and allow secure communication between the web server and the database.

## Architecture

Region: us-east-1

Main resources:

- VPC: CloudReadyOps-VPC
- VPC CIDR: 10.0.0.0/16
- Public Subnet: 10.0.1.0/24
- Private Subnet 1: 10.0.2.0/24
- Private Subnet 2: 10.0.3.0/24
- Internet Gateway: CloudReadyOps-IGW
- Web Server: Amazon EC2 with Ubuntu Server and Nginx
- Database: Amazon RDS MySQL
- MySQL port: 3306

The EC2 web server is located in the public subnet and receives HTTP traffic from the Internet.

The RDS database is not publicly accessible. MySQL traffic on port 3306 is only allowed from the Web Server Security Group.

## Lab 1 - Network Design

In Lab 1 I created the base network infrastructure.

VPC:

10.0.0.0/16

Public Subnet:

10.0.1.0/24

Public route:

0.0.0.0/0 -> Internet Gateway

Private Subnets:

10.0.2.0/24
10.0.3.0/24

Private route:

10.0.0.0/16 -> local

Web Security Group:

HTTP TCP 80 -> 0.0.0.0/0
SSH TCP 22 -> My public IP /32

Database Security Group:

MySQL TCP 3306 -> CloudReadyOps-SG-Web

This configuration allows public access to the web server while keeping the database isolated from the Internet.

## Lab 2 - Web Server

In Lab 2 I deployed an Ubuntu EC2 instance named:

CloudReadyOps-Web

The instance was deployed in the public subnet.

I connected to the server using SSH:

ssh -i CloudReadyOps-Key.pem ubuntu@<EC2_PUBLIC_IP>

Nginx was installed with:

sudo apt update
sudo apt install nginx

I verified the service with:

sudo systemctl status nginx

The static website was deployed in:

/var/www/html/index.html

The website was successfully accessed from a browser using the public IPv4 address of the EC2 instance.

## Lab 3 - Private Database

In Lab 3 I deployed an Amazon RDS MySQL database named:

cloudreadyops-db

The database uses:

- DB subnet group: cloudreadyops-db-subnet-group
- Public access: No
- Port: 3306
- Security Group: CloudReadyOps-SG-DB
- Deployment: Single-AZ

The DB subnet group contains the two private subnets located in different Availability Zones.

From the EC2 server I tested the connection to RDS with:

nc -vz <RDS_ENDPOINT> 3306

The connection to port 3306 was successful.

Then I connected to MySQL with:

mysql -h <RDS_ENDPOINT> -P 3306 -u admin -p

Inside the cloudreadyops database I created the required table:

CREATE TABLE Empleados (
    id INT PRIMARY KEY,
    nombre VARCHAR(50)
);

I inserted a test record:

INSERT INTO Empleados (id, nombre)
VALUES (1, 'Administrador');

Finally, I verified the data with:

SELECT * FROM Empleados;

Result:

+----+---------------+
| id | nombre        |
+----+---------------+
|  1 | Administrador |
+----+---------------+

## Security

Expected communication:

Internet -> Web Server :80
My PC -> Web Server :22
Web Server -> Database :3306
Internet -> Database BLOCKED

The RDS database has no public access and only accepts MySQL traffic from CloudReadyOps-SG-Web.

## Project Files

Proyecto CloudReadyOps/
|
|-- README.md
|-- index.html
|
|-- diagramas/
|   |-- diagramalab1.jpg
|   |-- cloud-ready-ops-final-architecture.png
|
|-- sql/
|   |-- schema.sql
|
|-- docs/
|   |-- baseline.txt
|
|-- screenshots/
    |-- capturas laboratorios.docx

## Evidence

The screenshots document contains evidence from Labs 1, 2 and 3, including:

- VPC, subnets and route tables
- Security Groups
- EC2 instance
- Nginx service
- Static website
- RDS configuration
- Port 3306 connectivity test
- SQL table creation and data verification

## Technologies Used

- AWS
- Amazon VPC
- Amazon EC2
- Amazon RDS
- MySQL
- Ubuntu Server
- Nginx
- SSH
- Git
- GitHub

## Author

Santiago Pérez

\# Cloud-Ready Ops



Cloud-Ready Ops is an AWS infrastructure and IT support demonstration project developed as a final integrative assignment.



The project started as a three-layer cloud infrastructure composed of networking, compute, and database services. It was later extended with a functional IT Support Portal to demonstrate a real end-to-end application flow using the deployed infrastructure.



\---



\## Project Objective



The objective of Cloud-Ready Ops is to design, deploy, configure, test, and document a cloud-ready infrastructure using AWS services while applying concepts related to:



\- Cloud computing

\- Networking

\- Linux administration

\- Web services

\- Database connectivity

\- Security

\- Troubleshooting

\- Monitoring

\- IT support operations



The final environment demonstrates communication between a public application server and a private database.



\---



\## Architecture



The solution is deployed in AWS in the `us-east-1` region.



\### Network



\- VPC: `CloudReadyOps-VPC`

\- CIDR: `10.0.0.0/16`



\### Public Subnet



\- Name: `CloudReadyOps-Public`

\- CIDR: `10.0.1.0/24`

\- Availability Zone: `us-east-1a`

\- Contains the EC2 web/application server

\- Has a route to the Internet Gateway



\### Private Subnet 1



\- Name: `CloudReadyOps-Private`

\- CIDR: `10.0.2.0/24`

\- Availability Zone: `us-east-1a`



\### Private Subnet 2



\- Name: `CloudReadyOps-Private-2`

\- CIDR: `10.0.3.0/24`

\- Availability Zone: `us-east-1b`



The private subnets are used by the Amazon RDS DB Subnet Group.



\---



\## Application Flow



The final application flow is:



```text

Browser

&#x20;  ↓

Internet

&#x20;  ↓

Internet Gateway

&#x20;  ↓

Amazon EC2

&#x20;  ↓

Nginx

&#x20;  ↓

Gunicorn

&#x20;  ↓

Flask Application

&#x20;  ↓

Amazon RDS MySQL

```



Nginx receives public HTTP traffic on TCP port `80`.



Gunicorn runs internally on the EC2 instance at:



```text

127.0.0.1:8000

```



The Flask application communicates with Amazon RDS MySQL through TCP port `3306`.



The database is not publicly accessible.



\---



\## Compute Layer



The web and application layer uses:



\- Amazon EC2

\- Ubuntu Server 24.04 LTS

\- Nginx

\- Gunicorn

\- Python

\- Flask



\### Nginx



Nginx acts as the public web server and reverse proxy.



It receives HTTP requests from the Internet on TCP port `80` and forwards them internally to Gunicorn.



\### Gunicorn



Gunicorn runs the Flask application locally on:



```text

127.0.0.1:8000

```



Port `8000` is not exposed to the Internet.



\### Flask



Flask provides the application logic for:



\- Authentication

\- User sessions

\- Role-based access

\- Ticket creation

\- Ticket management

\- System status checks

\- Database connectivity



\---



\## Database Layer



The database layer uses:



\- Amazon RDS

\- MySQL

\- Private network access

\- TCP port `3306`



Database name:



```text

cloudreadyops

```



Main application tables:



\- `users`

\- `tickets`



The original `Empleados` table is also preserved as evidence of the initial database connectivity laboratory.



\---



\## IT Support Portal



Cloud-Ready Ops includes a functional IT Support Portal running on the AWS infrastructure.



\### User Role



A standard user can:



\- Sign in

\- Create support tickets

\- Add a title and description

\- Select an incident category

\- Select a priority

\- View their tickets

\- Monitor ticket status

\- View the final resolution



Available incident categories include:



\- Network

\- Web

\- Database

\- Access

\- Other



Available priorities include:



\- Low

\- Medium

\- High

\- Critical



\### Administrator Role



An administrator can:



\- Sign in to the administration dashboard

\- View all support tickets

\- Identify the reporting user

\- Review incident information

\- Change ticket priority

\- Change ticket status

\- Add a resolution

\- Mark incidents as resolved



Available ticket statuses are:



\- Open

\- In Progress

\- Resolved



\### Demo Accounts



Two demonstration roles are configured:



```text

user\_demo

admin\_demo

```



Passwords are not stored in this repository.



User passwords are stored in the database as password hashes instead of plain text.



\---



\## System Status



The application includes a System Status page that provides a simple operational view of the environment.



It verifies:



\- Web application availability

\- Database connectivity



The database status is based on a real connection from the Flask application to Amazon RDS.



The application performs a simple SQL connectivity test:



```sql

SELECT 1;

```



Expected healthy state:



```text

Web Application: ONLINE

Database: ONLINE

```



This makes it possible to distinguish between an application problem and a database connectivity problem.



\---



\## Security Design



The infrastructure uses network segmentation and restricted access between components.



\### Web Security Group



Security Group:



```text

CloudReadyOps-SG-Web

```



Inbound access:



```text

HTTP

TCP 80

Source: 0.0.0.0/0

```



```text

SSH

TCP 22

Source: Administrator public IP /32

```



HTTP is publicly accessible because users need to access the web application.



SSH is restricted to the administrator's public IP.



\---



\### Database Security Group



Security Group:



```text

CloudReadyOps-SG-DB

```



Inbound access:



```text

MySQL

TCP 3306

Source: CloudReadyOps-SG-Web

```



The database does not accept MySQL connections directly from the Internet.



Only resources associated with the Web Security Group can access the database on TCP port `3306`.



\---



\## Amazon RDS Security



Amazon RDS is configured with:



```text

Publicly accessible: No

```



This means the database cannot be accessed directly from the Internet.



The expected communication path is:



```text

Internet

&#x20;  ↓

EC2

&#x20;  ↓

Private AWS Network

&#x20;  ↓

Amazon RDS MySQL

```



\---



\## Application Security



Sensitive configuration values are stored outside the application source code using environment variables.



The application uses a `.env` file on the server for values such as:



\- Database endpoint

\- Database username

\- Database password

\- Flask secret key



The `.env` file is excluded from GitHub.



The following sensitive files are not stored in this repository:



\- AWS SSH private key

\- Database password

\- Flask secret key

\- `.env`

\- Python virtual environment



\---



\## Routing



\### Public Route Table



The public subnet uses a route similar to:



```text

10.0.0.0/16 → local

0.0.0.0/0 → CloudReadyOps-IGW

```



This allows the EC2 instance in the public subnet to communicate with the Internet.



\### Private Route Table



The private subnets use local VPC routing:



```text

10.0.0.0/16 → local

```



They do not have a direct route to the Internet Gateway.



\---



\## Troubleshooting



The project includes a troubleshooting runbook and an infrastructure baseline.



The troubleshooting methodology follows this sequence:



```text

Symptom

&#x20;  ↓

Resource Status

&#x20;  ↓

Connectivity

&#x20;  ↓

Service

&#x20;  ↓

Port

&#x20;  ↓

Logs

&#x20;  ↓

Hypothesis

&#x20;  ↓

One Corrective Action

&#x20;  ↓

Validation

```



The main principle is:



```text

Symptom != Root Cause

```



A configuration should not be modified without evidence.



\---



\## Useful Troubleshooting Commands



\### Nginx Status



```bash

sudo systemctl status nginx

```



\### Cloud-Ready Ops Application Status



```bash

sudo systemctl status cloudreadyops

```



\### Test Nginx



```bash

curl -I http://localhost/login

```



Expected result:



```text

HTTP/1.1 200 OK

```



\### Test Flask / Gunicorn Directly



```bash

curl -I http://127.0.0.1:8000/login

```



Expected result:



```text

HTTP/1.1 200 OK

```



\### Nginx Configuration Test



```bash

sudo nginx -t

```



\### Nginx Logs



```bash

sudo tail -n 50 /var/log/nginx/error.log

```



```bash

sudo tail -n 50 /var/log/nginx/access.log

```



Real-time monitoring:



```bash

sudo tail -f /var/log/nginx/error.log

```



\### Application Logs



```bash

sudo journalctl -u cloudreadyops --no-pager -n 50

```



Real-time application logs:



```bash

sudo journalctl -u cloudreadyops -f

```



\### Database Connectivity



```bash

nc -vz <RDS\_ENDPOINT> 3306

```



Expected result:



```text

succeeded

```



\### Database DNS Resolution



```bash

getent hosts <RDS\_ENDPOINT>

```



The RDS endpoint should resolve to a private IP address inside the VPC.



\---



\## Troubleshooting Example



If the website is unavailable, the troubleshooting flow is:



```text

Is EC2 running?

&#x20;       ↓

Is Nginx active?

&#x20;       ↓

Does localhost respond?

&#x20;       ↓

Is cloudreadyops.service active?

&#x20;       ↓

Does 127.0.0.1:8000 respond?

&#x20;       ↓

Check application logs

&#x20;       ↓

Check database status

&#x20;       ↓

Check RDS connectivity

&#x20;       ↓

Apply one corrective action

&#x20;       ↓

Validate again

```



If Gunicorn and Flask respond internally but Nginx does not, the problem is likely related to Nginx or the reverse proxy configuration.



If the application works but the database is unavailable, database connectivity should be investigated separately.



\---



\## Infrastructure Baseline



The project includes a baseline containing the known-good state of the infrastructure.



The baseline documents values such as:



\- VPC CIDR

\- Subnet CIDRs

\- Availability Zones

\- Route tables

\- Security Groups

\- Ports

\- EC2 configuration

\- RDS configuration

\- Nginx status

\- Application service status

\- Gunicorn internal port

\- Expected system status



The baseline answers:



```text

How should the environment be configured when everything is working correctly?

```



The troubleshooting runbook answers:



```text

How should a problem be investigated?

```



\---



\## Database Schema



The SQL schema is documented in:



```text

sql/schema.sql

```



The script describes the main database structure required by the application.



Main tables:



```text

users

tickets

```



The `users` table stores:



\- Username

\- Password hash

\- Role

\- Creation date



The `tickets` table stores:



\- Reporting user

\- Title

\- Description

\- Category

\- Priority

\- Status

\- Resolution

\- Creation date

\- Update date



\---



\## Project Structure



```text

cloud-ready-ops/

│

├── app.py

├── requirements.txt

├── README.md

├── .gitignore

│

├── templates/

│   ├── base.html

│   ├── login.html

│   ├── user.html

│   ├── admin.html

│   ├── new\_ticket.html

│   ├── status.html

│   └── architecture.html

│

├── static/

│   └── style.css

│

├── sql/

│   └── schema.sql

│

├── diagramas/

│   └── cloudreadyopsvpc.png

│

├── docs/

│   ├── baseline.txt

│   └── troubleshooting documentation

│

└── screenshots/

&#x20;   └── laboratory and application evidence

```



\---



\## Technologies



The project uses:



\- Amazon Web Services

\- Amazon VPC

\- Amazon EC2

\- Amazon RDS

\- MySQL

\- Ubuntu Server

\- Linux

\- Nginx

\- Gunicorn

\- Python

\- Flask

\- HTML

\- CSS

\- Git

\- GitHub



\---



\## Project Evolution



\### Initial Stage



The first version of Cloud-Ready Ops demonstrated:



```text

Internet

&#x20;  ↓

Amazon EC2

&#x20;  ↓

Nginx Static Website

```



The EC2 instance was then connected to a private Amazon RDS MySQL database to validate communication between the compute and database layers.



\### Final Stage



The project was extended into a functional IT Support Portal:



```text

Browser

&#x20;  ↓

Nginx

&#x20;  ↓

Gunicorn

&#x20;  ↓

Flask

&#x20;  ↓

Amazon RDS MySQL

```



This allows the infrastructure to demonstrate a real application workflow instead of only a static website.



\---



\## End-to-End Demonstration



A complete application test can be performed using the following workflow:



```text

1\. Sign in as user\_demo



2\. Create a support ticket



3\. Verify that the ticket appears in the user portal



4\. Sign out



5\. Sign in as admin\_demo



6\. Review the support ticket



7\. Change its priority or status



8\. Add a resolution



9\. Mark the ticket as resolved



10\. Sign in again as user\_demo



11\. Verify the final status and resolution

```



The ticket can also be verified directly in Amazon RDS using SQL.



Example:



```sql

SELECT

&#x20;   tickets.id,

&#x20;   users.username,

&#x20;   tickets.title,

&#x20;   tickets.priority,

&#x20;   tickets.status

FROM tickets

JOIN users

&#x20;   ON tickets.user\_id = users.id;

```



This confirms the complete flow:



```text

Browser

&#x20;  ↓

Nginx

&#x20;  ↓

Gunicorn

&#x20;  ↓

Flask

&#x20;  ↓

Amazon RDS

&#x20;  ↓

MySQL Data

```



\---



\## Final Result



Cloud-Ready Ops demonstrates a complete cloud application environment composed of:



```text

Networking

\+

Compute

\+

Linux

\+

Web Server

\+

Application Server

\+

Web Application

\+

Authentication

\+

Role-Based Access

\+

Private Database

\+

SQL

\+

Security

\+

Monitoring

\+

Troubleshooting

```



The final result is a functional AWS environment where a public-facing application running on Amazon EC2 communicates securely with a private Amazon RDS MySQL database.



The project combines cloud infrastructure, networking, Linux services, application deployment, database connectivity, security controls, monitoring, documentation, and troubleshooting into a single working environment.


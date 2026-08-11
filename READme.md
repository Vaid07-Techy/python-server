# Server Status Dashboard

A simple Python Flask web application that displays server information.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- AWS EC2
- Git & GitHub

## Features

- Displays server status
- Shows hostname
- Shows operating system
- Shows Python version
- Shows server time

## Project Structure

``` 
python-server/ 
│ 
├── app.py 
├── requirements.txt 
└── README.md 
```

<b>app.py :</b> 

- Contains the Flask application and server information logic.

<b>requirements.txt :</b>

- Contains the Python packages required to run the application.

<b>README.md : </b>

- Contains information about the project and how to run it.


## Process :

## 1) Running the Project Locally (VS Code)

#### Step 1: Clone the Repository

Clone the repository using:

```bash
git clone "your-github-repository-url"
```

Go into the project folder:

```bash
cd python-server
```

#### Step 2: Create a Virtual Environment

Create a virtual environment using:

```bash
python -m venv venv
```

#### Step 3: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

#### Step 4: Install the Required Packages

```bash
pip install -r requirements.txt
```

#### Step 5: Run the Application

```bash
python app.py
```

The application will run on:

```text
http://127.0.0.1:5000
```

Open the address in your browser to view the dashboard.

## Output

![](./images/py2.png)

## 2) AWS EC2 Deployment

The Flask application was deployed directly on an **AWS EC2 instance**.

The application was run using Python and accessed through the EC2 instance's **public IP address**.

## Deployment Steps

### 1. Clone the GitHub Repository

Clone the project repository on the EC2 instance:

```bash
git clone <your-github-repository-url>
```

Go into the project directory:

```bash
cd python-server
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

Activate the virtual environment:

```bash
sudo bash venv/bin/activate
```

### 4. Install Required Packages

Install all the dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 5. Run the Flask Application

Start the Flask application:

```bash
python app.py
```

The application runs on port:

```text
5000
```

The application can then be accessed using the EC2 instance's public IP address:

```text
http://<EC2-PUBLIC-IP>:5000
```

For example:

```text
http://54.123.45.67:5000
```

> **Note:** The EC2 public IP in the example above is only for demonstration. Use the public IPv4 address assigned to your EC2 instance.

### Output :

![](./images/py1.png)

---

# EC2 Security Group

To access the Flask application from the internet, the EC2 instance's **Security Group** must allow inbound traffic on port `5000`.


### Example

| Type | Protocol | Port | Source |
|------|----------|------|--------|
| Custom TCP | TCP | 5000 | My IP |

> **Security Note:** Using `My IP` is recommended for testing because it restricts access to your current public IP address.
>
> Using `0.0.0.0/0` allows anyone on the internet to access port `5000`. This should generally be avoided unless there is a specific reason to expose the application publicly.

---

![](./images/py3.png)


## 🔄 Updating the Application

When changes are made to the project locally:

git add .
git commit -m "Update application"
git push

Then, on the EC2 instance:

git pull

After pulling the latest changes, restart the Flask application if it is currently running.

## Running Using Domain Name

You need to buy a domain name first,buy it from any platform(i used GoDaddy)

add A record in DNS :
![](./images/py5.png)

## Output

![](./images/py4.png)

## Deployment

The application is deployed on an AWS EC2 instance and accessed using a custom domain.
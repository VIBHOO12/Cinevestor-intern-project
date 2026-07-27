# cinevestor_backend.py
import os
from fastapi.staticfiles import StaticFiles
import pyodbc
import requests, json, base64, pyodbc
import uvicorn
import json
import datetime
import time
import threading
import aiofiles
from fastapi import FastAPI, Form, HTTPException, status, Body, Query, Request, UploadFile, File, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi.responses import HTMLResponse
from azure.identity import DefaultAzureCredential
from azure.mgmt.sql import SqlManagementClient
from azure.mgmt.sql.models import FirewallRule
from pydantic import BaseModel,EmailStr
from typing import List, Optional
import uuid
from io import BytesIO
# from contract_file import BASE64_PDF 
import base64
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
import math
import textwrap
import locale
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import Table, TableStyle, Image
import smtplib, ssl, os
from datetime import datetime as dt
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi import HTTPException, status
import urllib.parse
import urllib
import smtplib, ssl, pyodbc, secrets
from requests.auth import HTTPBasicAuth
from pydantic import BaseModel, EmailStr

current_date = datetime.datetime.now().strftime("%d-%m-%Y")
print("Available ODBC drivers:", pyodbc.drivers())
from fastapi import BackgroundTasks
import string
import secrets
from typing import Union
import html
from fastapi.responses import HTMLResponse
import re

# SMEPay 
# CLIENT_ID = "bc9f4e146112F597"
# CLIENT_SECRET = "1731b678b73722e1eb75de236f2ab0895c7ef9e2be1d68ac96eea23397b2c914"
# AUTH_URL = "https://extranet.smepay.in/api/wiz/external/auth"
# CREATE_ORDER_URL = "https://extranet.smepay.in/api/wiz/external/order/create"
# VALIDATE_ORDER_URL = "https://extranet.smepay.in/api/wiz/external/order/validate"

# SMEPay 
CLIENT_ID = "bc9f4e146112F597"
CLIENT_SECRET = "1731b678b73722e1eb75de236f2ab0895c7ef9e2be1d68ac96eea23397b2c914"
AUTH_URL = "https://extranet.smepay.in/api/external/auth"
CREATE_ORDER_URL = "https://extranet.smepay.in/api/external/order/create"
INITIATE_ORDER_URL = "https://extranet.smepay.in/api/external/order/initiate"
ORDER_STATUS_URL = "https://extranet.smepay.in/api/external/qr/status"
ORDER_VALIDATE_URL = "https://extranet.smepay.in/api/external/order/validate"
CALLBACK_URL = "http://4.187.209.83:8002/api/payment/callback"

# SMEPay 
# CLIENT_ID = "bc9f4e146112F597"
# CLIENT_SECRET = "1731b678b73722e1eb75de236f2ab0895c7ef9e2be1d68ac96eea23397b2c914"
# # AUTH_URL = "https://extranet.smepay.in/api/wiz/external/auth"
# AUTH_URL = "https://extranet.smepay.in/api/external/auth"
# # CREATE_ORDER_URL = "https://extranet.smepay.in/api/wiz/external/order/create"
# CREATE_ORDER_URL = "https://extranet.smepay.in/api/external/order/create"
# VALIDATE_ORDER_URL = "https://extranet.smepay.in/api/wiz/external/order/validate"
# Initiate_Payment_URL = "https://extranet.smepay.in/api/external/order/initiate"


# --- Azure Credentials & Configuration ---
SUBSCRIPTION_ID = "39e3bca5-593c-4788-89db-7198684019c9"
RESOURCE_GROUP_NAME = "vithalvisionltd"
SERVER_NAME = "cinevestor-server"    # logical server name in Azure (not fqdn)
RULE_NAME = "AllowLocalMachine"

# --- Database Credentials ---
DB_SERVER = "cinevestor-server.database.windows.net"  # ✅ use FQDN for Azure SQL
DB_DATABASE = "cinevestor-database"
DB_USERNAME = "cinevestor-server-admin"
DB_PASSWORD = "CineVision@789"
DB_DRIVER = "{ODBC Driver 18 for SQL Server}"


# --- DIGIO CONFIG ---
DIGIO_UPLOAD_URL = "https://ext.digio.in:444/v2/client/document/uploadpdf"
E_SIGN_CLIENT_ID = "ACK250702125617236HWVH67EEW9MSKT"
E_SIGN_CLIENT_SECRET = "92KPC4Y4OOHIAFIHJVO2TSAW7WRCV48O"


# ------------------ CONFIG ------------------
GET_DOC_DETAILS_DIGIO_URL = "https://ext.digio.in:444/v2/client/document"
DIGIO_CLIENT_ID = "ACK250702125617236HWVH67EEW9MSKT"
DIGIO_CLIENT_SECRET = "92KPC4Y4OOHIAFIHJVO2TSAW7WRCV48O"

# Basic Auth header
auth_bytes = f"{E_SIGN_CLIENT_ID}:{E_SIGN_CLIENT_SECRET}".encode("utf-8")
AUTH_HEADER = "Basic " + base64.b64encode(auth_bytes).decode("utf-8")


access_token = None
token_expiry = None

# --- FastAPI App Setup ---
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*", "http://localhost:3000"],    # Add your frontend origin here
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Models ---
class BlogPost(BaseModel):
    title: str
    slug: str
    content: str
    meta_description: str
    status: str
    scheduleDate: Optional[str] = None
    featuredImage: Optional[str] = None
    categories: List[str]
    tags: List[str]

# --- Public IP & Azure Firewall Update Logic ---
def get_public_ip():
    try:
        return requests.get("https://api.ipify.org", timeout=5).text.strip()
    except Exception as e:
        print("❌ Error getting public IP:", e)
        return None

def update_azure_firewall(ip_address):
    try:
        credential = DefaultAzureCredential()
        sql_client = SqlManagementClient(credential, SUBSCRIPTION_ID)
        sql_client.firewall_rules.create_or_update(
            resource_group_name=RESOURCE_GROUP_NAME,
            server_name=SERVER_NAME,
            firewall_rule_name=RULE_NAME,
            start_ip_address=ip_address,
            end_ip_address=ip_address
        )
        print(f"✅ Firewall updated with IP {ip_address}")
        time.sleep(60)  # wait for Azure to apply the rule
    except Exception as e:
        print("❌ Error updating firewall:", e)

def auto_refresh_firewall(interval: int = 300):
    last_ip = None
    while True:
        current_ip = get_public_ip()
        if current_ip and current_ip != last_ip:
            update_azure_firewall(current_ip)
            last_ip = current_ip
            print("⏳ Waiting 60s for firewall rule to apply...")
            time.sleep(60)
        time.sleep(interval)

# --- Database Connection (Defined twice in original code, consolidating here) ---
def get_db_connection():
    connection_string = (
        f"DRIVER={DB_DRIVER};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={DB_DATABASE};"
        f"UID={DB_USERNAME};"
        f"PWD={DB_PASSWORD};"
        "Encrypt=yes;"
        "TrustServerCertificate=no;"
        "Connection Timeout=30;"
    )
    try:
        conn = pyodbc.connect(connection_string)
        return conn
    except pyodbc.Error as ex:
        print(f"❌ Database connection error: {ex}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database connection failed: {ex}"
        )

# --- Digio KYC Credentials (Defined twice in original code, consolidating here) ---
DIGIO_KYC_BASE_URL = "https://ext.digio.in:444/client/kyc/v2"
DIGIO_KYC_URL = "https://ext.digio.in:444/client/kyc/v2/request/with_template"
DIGIO_KYC_AUTH = ("ACK250702125617236HWVH67EEW9MSKT", "92KPC4Y4OOHIAFIHJVO2TSAW7WRCV48O")


# --- Pydantic Models ---
class KycRequest(BaseModel):
    customer_identifier: str # Phone number
    customer_name: str

class KycStatusRequest(BaseModel):
    kyc_id: str
    customer_identifier: str # Phone number

class DbKycRequest(BaseModel):
    kyc_id: str

@app.post("/api/initiate-kyc")
def initiate_kyc(req: KycRequest):
    """Initiates the KYC process via Digio."""
    payload = {
        "customer_identifier": req.customer_identifier,
        "customer_name": req.customer_name,
        "template_name": "CINEVESTOR_CONTRIBUTORS",
        "notify_customer": True,
        "generate_access_token": True,
        "request_details": {}
    }
    try:
        response = requests.post(
            DIGIO_KYC_URL,
            auth=DIGIO_KYC_AUTH,
            json=payload,
            timeout=60
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"KYC initiation failed: {e}")

@app.post("/api/check-kyc-status")
def check_kyc_status(req: KycStatusRequest):
    """
    Checks KYC status with Digio and saves data to DB if approved.
    Uses [dbo].[ContributorUsers] and [dbo].[KycRecords] with userId column.
    """
    # ✅ FIX: Define the 'url' variable here
    url = f"{DIGIO_KYC_BASE_URL}/{req.kyc_id}/response"
    conn = None

    # Initialize variables
    aadhaar_no = pan_no = full_name = dob = address = None
    pan_verified_name = None
    bank_acc_no = bank_ifsc = bank_holder_name = bank_status = None
    user_id = None
    full_response_json = "{}"

    try:
        # 1. Fetch KYC Status from Digio
        response = requests.post(url, auth=DIGIO_KYC_AUTH, timeout=30)
        response.raise_for_status()
        digio_data = response.json()
        kyc_status = digio_data.get('status')
        full_response_json = json.dumps(digio_data)

        # 2. Only process if approved
        if kyc_status == "approved":
            conn = get_db_connection()
            cursor = conn.cursor()

            # Fetch userId (UUID) using phone from dbo.ContributorUsers
            cursor.execute("SELECT userId FROM dbo.ContributorUsers WHERE mobilenumber = ?", req.customer_identifier)
            user_record = cursor.fetchone() 
            
            if user_record is None:
                if conn: 
                    conn.close() 
                    conn = None # Fixes: pyodbc.ProgrammingError: Attempt to use a closed connection.
                raise HTTPException(status_code=404, detail=f"Contributor User not found for mobile number: {req.customer_identifier}. KYC data cannot be linked.")
            
            user_id = user_record[0]
            # --- End User ID Fetch ---
            
            # --- Extract KYC Details from Digio Response ---
            
            # 2.1 Digilocker Action (for Aadhaar and PAN details)
            digilocker_action = next((a for a in digio_data.get('actions', []) if a.get('type') == 'digilocker' and a.get('status') == 'approved'), None)

            if digilocker_action:
                aadhaar_details = digilocker_action.get('details', {}).get('aadhaar', {})
                pan_details = digilocker_action.get('details', {}).get('pan', {})
                
                # Aadhaar Details Extraction 
                aadhaar_no = aadhaar_details.get('id_number') 
                full_name = aadhaar_details.get('name')
                dob = aadhaar_details.get('dob')
                
                # Aadhaar Address Extraction 
                address_parts = [
                    aadhaar_details.get('current_address'),
                    aadhaar_details.get('permanent_address')
                ]
                address = next((part for part in address_parts if part), None)
                
                # PAN Details
                pan_no = pan_details.get('id_number')
                pan_verified_name = pan_details.get('name') 
            
            # 2.2 Bank Verification Action (Type: 'penny_drop')
            bank_action = next((a for a in digio_data.get('actions', []) if a.get('type') == 'penny_drop' and a.get('status') == 'approved'), None)
            
            if bank_action:
                bank_details = bank_action.get('details', {})
                # Bank Details Extraction 
                bank_acc_no = bank_details.get('beneficiary_account_no')
                bank_ifsc = bank_details.get('ifsc')
                bank_holder_name = bank_details.get('beneficiary_name_with_bank') 
                bank_status = bank_details.get('status') # Should be 'COMPLETED'
            
            # --- Validation before saving ---
            if not aadhaar_no or not pan_no:
                if conn: conn.close()
                conn = None # Fixes: pyodbc.ProgrammingError: Attempt to use a closed connection.
                # 🛑 Critical KYC fields missing even if Digio said "approved"
                raise HTTPException(status_code=500, detail="KYC approved but failed to extract critical Aadhaar or PAN data from Digio response.")
            
            
            # --- Save/Update DB ---
            
            # B. Check existence before inserting into KycRecords
            check_existence_sql = "SELECT kycRecordId FROM [dbo].[KycRecords] WHERE kycRecordId = ?"
            cursor.execute(check_existence_sql, req.kyc_id)
            existing_record = cursor.fetchone()

            if existing_record is None:
                # If record DOES NOT exist, proceed with INSERT into [dbo].[KycRecords]
                insert_kyc_record_sql = """
                    INSERT INTO [dbo].[KycRecords] 
                    (kycRecordId, MobileNumber, userId, aadhaarMaskedId, panNumber, aadhaarVerifiedName, aadhaarDOB, aadhaarAddress, kycStatus, fullResponseJSON, 
                     panVerifiedName, bankAccNumber, bankAccIFSC, bankVerificationName, bankStatus, CreatedAt)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, GETDATE())
                """
                
                # 🛑 FIX: Convert all potential None values to empty strings ""
                params = (
                    req.kyc_id, 
                    req.customer_identifier,       # MobileNumber (string)
                    user_id,                      # userId (UUID) 
                    aadhaar_no if aadhaar_no is not None else "", 
                    pan_no if pan_no is not None else "", 
                    full_name if full_name is not None else "", 
                    dob if dob is not None else "", 
                    address if address is not None else "", 
                    kyc_status if kyc_status is not None else "data_missing", 
                    full_response_json, 
                    pan_verified_name if pan_verified_name is not None else "", 
                    bank_acc_no if bank_acc_no is not None else "", 
                    bank_ifsc if bank_ifsc is not None else "", 
                    bank_holder_name if bank_holder_name is not None else "", 
                    bank_status if bank_status is not None else "NA") 

                cursor.execute(insert_kyc_record_sql, *params)
                
                print(f"✅ KycRecord inserted for KycID: {req.kyc_id} with userId: {user_id}")
            else:
                print(f"⚠️ Warning: KycRecord already exists for KycID: {req.kyc_id}. Skipping INSERT.")
            
            conn.commit()
            return {"status": kyc_status, "message": "KYC Approved and data successfully processed.", "extracted_data": {"AadhaarNo": aadhaar_no, "PanNo": pan_no, "BankStatus": bank_status}}

        # 3. Handle Non-Approved Status 
        return digio_data 

    except requests.exceptions.RequestException as e:
        print(f"❌ KYC status check failed (Digio Request): {e}")
        raise HTTPException(status_code=500, detail=f"KYC status check failed: Internal server communication error.")
    except pyodbc.Error as db_err:
        print(f"❌ Database error during save: {db_err}")
        if conn:
            conn.rollback() 
        raise HTTPException(status_code=500, detail=f"Database error while saving KYC details: {db_err}")
    except Exception as e:
        print(f"❌ General Server Error: {e}")
        raise HTTPException(status_code=500, detail=f"An unexpected server error occurred: {e}")
    finally:
        if conn:
            conn.close()
            
            # (Assuming necessary imports like 'get_db_connection', 'HTTPException', and 'pyodbc' are available)

@app.get("/api/get-kyc-status-by-user")
def get_kyc_status_by_user(customer_identifier: str):
    """
    Checks if a user's KYC is already approved based on their mobile number.
    Returns the latest approved KYC data or status: 'pending'/'not_registered'.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # 1. Fetch userId (UUID) using phone from dbo.ContributorUsers
        cursor.execute("SELECT userId FROM dbo.ContributorUsers WHERE mobilenumber = ?", customer_identifier)
        user_record = cursor.fetchone()
        
        if user_record is None:
            # User not found in ContributorUsers
            return {"status": "not_registered", "message": f"User not found for mobile number: {customer_identifier}"}
        
        user_id = user_record[0]
        
        # 2. Check for the latest approved KycRecord for this userId
        check_kyc_sql = """
            SELECT TOP 1 aadhaarMaskedId, panNumber, bankStatus 
            FROM [dbo].[KycRecords] 
            WHERE userId = ? AND kycStatus = 'approved' 
            ORDER BY CreatedAt DESC
        """
        cursor.execute(check_kyc_sql, user_id)
        kyc_record = cursor.fetchone()

        if kyc_record:
            # If an approved record is found, return the data
            return {
                "status": "approved",
                "message": "KYC is already approved.",
                "extracted_data": {
                    "AadhaarNo": kyc_record[0],
                    "PanNo": kyc_record[1],
                    "BankStatus": kyc_record[2]
                }
            }
        else:
            # If user exists but no approved record
            return {"status": "pending", "message": "KYC is initiated but not yet approved."}

    except pyodbc.Error as db_err:
        print(f"❌ Database error during KYC status retrieval: {db_err}")
        raise HTTPException(status_code=500, detail=f"Database error: {db_err}")
    except Exception as e:
        print(f"❌ General Server Error: {e}")
        raise HTTPException(status_code=500, detail=f"An unexpected server error occurred: {e}")
    finally:
        if conn:
            conn.close()

# The @app.post("/api/check-kyc-status") block follows here unchanged...
# ... (rest of the FastAPI code, like get_kyc_details_from_db) ...
@app.post("/api/get-kyc-details-from-db")
def get_kyc_details_from_db(req: DbKycRequest):
    """Fetches full KYC details from the database using kycRecordId."""
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # 1. Fetch all required fields along with fullResponseJSON
        fetch_sql = """
            SELECT kycStatus, aadhaarVerifiedName, aadhaarAddress, bankAccNumber, bankAccIFSC, bankVerificationName, bankStatus, fullResponseJSON, userId
            FROM [dbo].[KycRecords]
            WHERE kycRecordId = ?;
        """
        cursor.execute(fetch_sql, req.kyc_id)
        record = cursor.fetchone()

        if record is None:
            raise HTTPException(status_code=404, detail=f"KYC record not found for KycID: {req.kyc_id}. Please check the ID.")

        # Map results to variables by index
        kyc_status, aadhaar_name, aadhaar_address, bank_acc_number, bank_ifsc, bank_verification_name, bank_status, json_string, user_id = record # Added user_id

        # 2. JSON string ko Python dictionary mein load karein
        digio_data = json.loads(json_string) if json_string else {}
        
        # 3. 🔍 DEBUG LOGIC: Raw data parts nikalte hain (irrespective of status)
        
        digilocker_action = next((a for a in digio_data.get('actions', []) if a.get('type') == 'digilocker'), None)
        bank_action_raw = next((a for a in digio_data.get('actions', []) if a.get('type') == 'bank_account_verification'), None)
        
        aadhaar_gender_from_full_json = "Not Found in JSON"
        raw_aadhaar_poa = {}
        raw_bank_action_full = {}
        
        if digilocker_action:
            aadhaar_details = digilocker_action.get('details', {}).get('aadhaar', {})
            aadhaar_gender_from_full_json = aadhaar_details.get('gender', "Not Found")
            raw_aadhaar_poa = aadhaar_details.get('poa', {})
            
        if bank_action_raw:
            raw_bank_action_full = bank_action_raw 
        
        # 4. Final Result Return karein
        return {
            "kyc_id": req.kyc_id,
            "status": kyc_status,
            "data_from_kyc_records_table": {
                "user_id": user_id, # Added user_id
                "aadhaar_verified_name": aadhaar_name,
                "aadhaar_address": aadhaar_address,
                "bank_acc_number": bank_acc_number,
                "bank_ifsc": bank_ifsc,
                "bank_verification_name": bank_verification_name,
                "bank_status": bank_status,
            },
            "data_extracted_from_full_json": {
                "aadhaar_gender": aadhaar_gender_from_full_json, 
                "digio_actions_count": len(digio_data.get('actions', []))
            },
            "DEBUG_RAW_DATA": {
                "RAW_AADHAAR_POA": raw_aadhaar_poa,
                "RAW_BANK_ACTION_STATUS": raw_bank_action_full.get('status', 'ACTION NOT FOUND'),
                "RAW_BANK_DETAILS_FULL": raw_bank_action_full.get('details', {})
            }
        }

    except pyodbc.Error as db_err:
        raise HTTPException(status_code=500, detail=f"Database fetch failed: Check column names in SQL query. Actual Error: {db_err}")
    except json.JSONDecodeError as json_err:
        raise HTTPException(status_code=500, detail=f"Database fetch successful, but JSON decoding failed. Error: {json_err}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected server error occurred: {e}")
    finally:
        if conn:
            conn.close()

# --- Pydantic Models for DB Fetch ---
class DbKycRequest(BaseModel):
    kyc_id: str

DIGIO_BANK_CLIENT_ID = "ACK250701155219586ZPF1RKWPA7JULS"
DIGIO_BANK_CLIENT_SECRET = "2OBZDDDJ6NO1OK3DHJTNLA9G9MM5ASLW"


class BankAccountVerificationRequest(BaseModel):
    beneficiary_account_no: str
    beneficiary_ifsc: str
    beneficiary_name: Optional[str] = None
    unique_request_id: Optional[str] = None
    validation_mode: Optional[str] = "PENNY_DROP"
    amount: Optional[int] = 1

@app.post("/api/verify-bank-account")
def verify_bank_account(req: BankAccountVerificationRequest):
    """
    Verifies a bank account using Digio's Penny Drop API.
    """
    payload = {
        "beneficiary_account_no": req.beneficiary_account_no,
        "beneficiary_ifsc": req.beneficiary_ifsc,
        "beneficiary_name": req.beneficiary_name,
        "unique_request_id": req.unique_request_id or f"req_{uuid.uuid4()}",
        "validation_mode": req.validation_mode,
        "amount": req.amount
    }

    try:
        response = requests.post(
            DIGIO_BANK_API_URL,
            auth=(DIGIO_BANK_CLIENT_ID, DIGIO_BANK_CLIENT_SECRET),
            json=payload,
            timeout=60  # Bank verification can sometimes take longer
        )
        
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()
        
        # Return the successful JSON response from Digio
        return response.json()

    except requests.exceptions.HTTPError as http_err:
        # Try to parse the error response from Digio, otherwise return the text
        try:
            error_details = response.json()
        except json.JSONDecodeError:
            error_details = {"message": response.text}
        
        print(f"❌ HTTP error during bank verification: {http_err} - {error_details}")
        raise HTTPException(
            status_code=response.status_code,
            detail=error_details
        )
    except requests.exceptions.RequestException as e:
        print(f"❌ Request exception during bank verification: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to connect to verification service: {e}"
        )

# ------------------ Access Token ------------------
def get_access_token():
    global access_token, token_expiry
    # (Your existing get_access_token function is correct, no changes needed.)
    if access_token and token_expiry and time.time() < token_expiry:
        return access_token
    try:
        payload = {"client_id": CLIENT_ID, "client_secret": CLIENT_SECRET}
        response = requests.post(AUTH_URL, json=payload, timeout=60)
        data = response.json()
        if response.status_code == 200 and "access_token" in data:
            access_token = data["access_token"]
            token_expiry = time.time() + data.get("expires_in", 600)
            return access_token
        else:
            raise HTTPException(status_code=401, detail=data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Auth failed: {str(e)}")

# CORRECTED: This model accurately reflects the minimal SMEPay webhook payload.
class SMEPayCallback(BaseModel):
    ref_id: str
    transaction_id: str
    status: str
    processed_at: str  # Change from datetime to str
    created_at: str    # Change from datetime to str
    amount: str        # Change from float to str

# --- Pydantic Models ---
class Contribution(BaseModel):
    name: str
    email: str
    mobile: str
    projectId: str      # ✅ Use ProjectID instead of Project
    amount: float
    username: str
    userId: str


# ------------------ RESPONSE MODELS ------------------
# Since the response is very dynamic, we will use a generic object model

class DocumentResponse(BaseModel):
    data: dict
@app.get("/api/health")
def health():
    return {"status": "ok"}

# -----------------------------
# REQUEST MODEL
# -----------------------------
class SubscribeRequest(BaseModel):
    email: EmailStr

# -----------------------------
# SUBSCRIBE ENDPOINT
# -----------------------------
@app.post("/api/subscribe")
def subscribe_email(data: SubscribeRequest):
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if already subscribed
        cursor.execute(
            "SELECT COUNT(*) FROM dbo.subscribers WHERE email = ?",
            (data.email,)
        )

        if cursor.fetchone()[0] > 0:
            return {"status": "already_subscribed"}

        # Insert new subscriber
        cursor.execute(
            """
            INSERT INTO dbo.subscribers (email, subscribed_at, welcome_sent)
            VALUES (?, GETDATE(), 0)
            """,
            (data.email,)
        )

        conn.commit()
        return {"status": "success"}

    except Exception as e:
        print("Subscribe API error:", e)
        raise HTTPException(status_code=500, detail="Internal Server Error")

    finally:
        if conn:
            conn.close()



# ------------------ ROUTES ------------------
@app.get("/get-doc-details/{doc_id}", response_model=DocumentResponse)
def get_document_details(doc_id: str):
    """
    Fetch complete document details from Digio API for a given doc_id.
    """
    url = f"{GET_DOC_DETAILS_DIGIO_URL}/{doc_id}"
    try:
        response = requests.get(url, auth=HTTPBasicAuth(DIGIO_CLIENT_ID, DIGIO_CLIENT_SECRET))
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        raise HTTPException(status_code=response.status_code, detail=f"Digio API error: {e}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal error: {e}")

    data = response.json()
    return JSONResponse(content={"data": data})

# ------------------ RUN COMMAND ------------------
# Run with: uvicorn digio_document_api:app --reload --port 8000
# ---------------- Models ----------------
class SMEPayAuthResponse(BaseModel):
    access_token: str
    environment: str
    expires_in: int
    token_type: str

    
class SMEPayOrderRequest(BaseModel):
    name: str
    email: str
    mobile: str
    projectId: str
    amount: float
    username: str
    userId: str

class SMEPayOrderResponse(BaseModel):
    amount: float
    callback_url: str
    customer_details: dict
    message: str
    order_id: str
    order_slug: str
    payment_status: str
    payment_url: str
    ref_id: str
    status: bool
    expires_at: Optional[int]
    external_reference_id: Optional[str]
    intents: Optional[dict]
    payment_link: Optional[str]
    qr_code: Optional[str]
    transaction_id: Optional[str]

# ---------------- Helper Functions ----------------
def get_access_token() -> str:
    payload = {"client_id": CLIENT_ID, "client_secret": CLIENT_SECRET}
    response = requests.post(AUTH_URL, json=payload, timeout=60)
    data = response.json()
    if response.status_code != 200 or "access_token" not in data:
        raise HTTPException(status_code=500, detail=f"Auth failed: {data}")
    return data["access_token"]


def extract_transaction_id(payment_link: str) -> str:
    """Extract transaction_id from UPI payment link (tr parameter)."""
    parsed = urllib.parse.urlparse(payment_link)
    query_params = urllib.parse.parse_qs(parsed.query)
    return query_params.get("tr", [None])[0]


def get_project_title(project_id: str):
    """Fetch project title from Projects table based on ProjectID."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT Title FROM Projects WHERE ProjectID = ?", (project_id,))
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None
    except Exception as e:
        print(f"Error fetching project title: {e}")
        return None


# ---------------- API 1: Auth ----------------
@app.get("/api/smepay_auth", response_model=SMEPayAuthResponse)
def smepay_auth():
    token_data = get_access_token()
    return {
        "access_token": token_data,
        "environment": "live",
        "expires_in": 600,
        "token_type": "Bearer"
    }


# ---------------- API 2: Create Order + Initiate Payment ----------------
@app.post("/api/smepay_order", response_model=SMEPayOrderResponse)
def smepay_order(order_request: SMEPayOrderRequest):
    try:
        token = get_access_token()
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

        # 1️⃣ Generate unique reference id
        ref_id = str(uuid.uuid4())[:12]

        # 2️⃣ Get project title from DB
        project_title = get_project_title(order_request.projectId) or "Untitled Project"

        # 3️⃣ Create Order
        payload_create = {
            "client_id": CLIENT_ID,
            "amount": str(order_request.amount),
            "order_id": ref_id,
            "callback_url": CALLBACK_URL,
            "customer_details": {
                "email": order_request.email,
                "mobile": order_request.mobile,
                "name": order_request.name
            }
        }

        resp_create = requests.post(CREATE_ORDER_URL, headers=headers, json=payload_create, timeout=60)
        data_create = resp_create.json()
        if resp_create.status_code != 200 or not data_create.get("status"):
            raise HTTPException(status_code=500, detail=f"Order creation failed: {data_create}")

        # 4️⃣ Initiate Payment
        payload_initiate = {"client_id": CLIENT_ID, "slug": data_create.get("order_slug")}
        resp_initiate = requests.post(INITIATE_ORDER_URL, headers=headers, json=payload_initiate, timeout=60)
        data_initiate = resp_initiate.json()
        if resp_initiate.status_code != 200 or not data_initiate.get("status"):
            raise HTTPException(status_code=500, detail=f"Payment initiation failed: {data_initiate}")

        # 5️⃣ Extract transaction_id
        payment_link = data_initiate.get("payment_link")
        transaction_id = extract_transaction_id(payment_link)

        # 6️⃣ Store in Azure DB (ProjectID + ProjectTitle)
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO SMEPayOrders
            (OrderID, Username, Name, Email, Mobile, Amount, CreatedAt, OrderSlug, UserId, 
             ProjectID, ProjectTitle, Status, TransactionID, ReferenceID, PaymentURL, 
             InitiatedAt, PaymentInitiatedAt)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data_create.get("order_id"),
            order_request.username,
            order_request.name,
            order_request.email,
            order_request.mobile,
            data_create.get("amount"),
            datetime.datetime.utcnow(),
            data_create.get("order_slug"),
            order_request.userId,
            order_request.projectId,
            project_title,
            data_create.get("payment_status"),
            transaction_id,
            data_create.get("ref_id"),
            data_create.get("payment_url"),
            datetime.datetime.utcnow(),
            datetime.datetime.utcnow()
        ))

        conn.commit()
        conn.close()

        # 7️⃣ Merge responses
        merged_response = {
            "amount": data_create.get("amount"),
            "callback_url": data_create.get("callback_url"),
            "customer_details": data_create.get("customer_details"),
            "message": data_create.get("message"),
            "order_id": data_create.get("order_id"),
            "order_slug": data_create.get("order_slug"),
            "payment_status": data_create.get("payment_status"),
            "payment_url": data_create.get("payment_url"),
            "ref_id": data_create.get("ref_id"),
            "status": data_create.get("status"),
            "expires_at": data_initiate.get("expires_at"),
            "external_reference_id": data_initiate.get("external_reference_id"),
            "intents": data_initiate.get("intents"),
            "payment_link": payment_link,
            "qr_code": data_initiate.get("qr_code"),
            "transaction_id": transaction_id
        }

        return merged_response

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------------- Models ----------------
class SMEPayStatusRequest(BaseModel):
    slug: str
    ref_id: str


class SMEPayStatusResponse(BaseModel):
    status: bool
    order_id: Optional[str] = None
    payment_status: Optional[str] = None
    amount: Optional[float] = None
    provider: Optional[str] = None
    created_at: Optional[int] = None
    processed_at: Optional[int] = None


class SMEPayValidateRequest(BaseModel):
    amount: float
    slug: str


class SMEPayValidateResponse(BaseModel):
    status: bool
    message: Optional[str] = None
    order_id: Optional[str] = None
    payment_status: Optional[str] = None
    provider: Optional[str] = None
    processed_at: Optional[int] = None
    created_at: Optional[int] = None


@app.post("/api/smepay_status", response_model=SMEPayStatusResponse)
def smepay_status(status_request: SMEPayStatusRequest):
    """
    Check QR payment status from SMEPay and update only PaymentStatus & Amount fields in DB.
    """
    try:
        # 1️⃣ Get access token
        token = get_access_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

        # 2️⃣ Prepare payload
        payload = {
            "client_id": CLIENT_ID,
            "slug": status_request.slug,
            "ref_id": status_request.ref_id
        }

        # 3️⃣ Call SMEPay QR status API
        resp = requests.post(
            ORDER_STATUS_URL,
            headers=headers, json=payload, timeout=60
        )

        data = resp.json()
        if resp.status_code != 200:
            raise HTTPException(status_code=500, detail=f"Status API failed: {data}")

        # ✅ Extract response data
        status = data.get("status", False)
        payment_status = data.get("payment_status")
        amount = data.get("amount")
        order_id = data.get("order_id")
        provider = data.get("provider")
        created_at = data.get("created_at")
        processed_at = data.get("processed_at")

        # 4️⃣ Update only PaymentStatus and Amount
        conn = get_db_connection()
        cursor = conn.cursor()

        update_query = """
            UPDATE SMEPayOrders
            SET 
                PaymentStatus = ?, 
                Amount = ?
            WHERE ReferenceID = ?
        """
        cursor.execute(update_query, (
            payment_status,
            amount,
            status_request.ref_id
        ))

        conn.commit()
        conn.close()

        # 5️⃣ Return response to client
        return SMEPayStatusResponse(
            status=status,
            order_id=order_id,
            payment_status=payment_status,
            amount=amount,
            provider=provider,
            created_at=created_at,
            processed_at=processed_at
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------------- API 4: Order Validate ----------------
@app.post("/api/smepay_validate", response_model=SMEPayValidateResponse)
def smepay_validate(validate_request: SMEPayValidateRequest):
    """
    Validate payment order using SMEPay order validation API.
    """
    try:
        token = get_access_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

        payload = {
            "client_id": CLIENT_ID,
            "amount": validate_request.amount,
            "slug": validate_request.slug
        }

        resp = requests.post(
            ORDER_VALIDATE_URL,
            headers=headers, json=payload, timeout=60
        )

        data = resp.json()
        if resp.status_code != 200:
            raise HTTPException(status_code=500, detail=f"Validate API failed: {data}")

        # ✅ Safely handle optional fields
        return SMEPayValidateResponse(
            status=data.get("status", False),
            message=data.get("message"),
            order_id=data.get("order_id"),
            payment_status=data.get("payment_status"),
            provider=data.get("provider"),
            processed_at=data.get("processed_at"),
            created_at=data.get("created_at")
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



# ------------------ SMTP Configuration ------------------
SMTP_SERVER = "s2969.sgp1.stableserver.net"
SMTP_PORT = 465
SMTP_USER = "donotreply@cinevestor.in"
SMTP_PASSWORD = "CineVision@789"
SENDER_EMAIL = SMTP_USER

# ------------------ Paths ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RECEIPT_DIR = os.path.join(BASE_DIR, "receipts")
os.makedirs(RECEIPT_DIR, exist_ok=True)

# ✅ Logo paths (make sure these images exist)
LOGO_LEFT = os.path.join(BASE_DIR, "vithal_logo.png")
LOGO_RIGHT = os.path.join(BASE_DIR, "cinevestor_logo.png")
# ------------------ Request Schema ------------------
class SMEPayCallback(BaseModel):
    order_id: str
    transaction_id: str
    amount: float
    payment_status: str
    processed_at: str = None
    created_at: str = None

def generate_receipt_pdf(data):
    pdf_filename = f"receipt_{data['transaction_id']}.pdf"
    pdf_path = os.path.join(RECEIPT_DIR, pdf_filename)

    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4

    # ---------------- Header ----------------
    try:
        # 🖼️ Bigger and aligned logos (left & right)
        if os.path.exists(LOGO_LEFT):
            c.drawImage(LOGO_LEFT, 20, height - 94, width=100, height=60, preserveAspectRatio=True)
        if os.path.exists(LOGO_RIGHT):
            c.drawImage(LOGO_RIGHT, width - 160, height - 95, width=100, height=90, preserveAspectRatio=True)
    except Exception as e:
        print("⚠️ Logo load error:", e)

    # ---------------- Company Info ----------------
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(width / 2, height - 40, "VITHAL VISIONS PRIVATE LIMITED")

    c.setFont("Helvetica", 11)
    c.drawCentredString(width / 2, height - 55, "Cinevestor Platform")

    c.setFont("Helvetica", 9)
    c.drawCentredString(width / 2, height - 70,
        "CIN: U59141PN2025PTC237150 | GSTN: 27AAKCV6810E1Z9 | DPIIT: DIPP188934")
    c.drawCentredString(width / 2, height - 83,
        "Registered Address: Daya House Khairlanji Road, Tirora, Dist. Gondia – 441911, Maharashtra, India")
    c.drawCentredString(width / 2, height - 96, "Contact Email: legal@cinevestor.in")

    c.line(40, height - 105, width - 40, height - 105)

    # ---------------- Transaction Details Table ----------------
    y = height - 150
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y + 10, "Transaction Details")
    y -= 10

    table_data = [
        ["Field", "Value"],
        ["Date", dt.now().strftime("%Y-%m-%d %H:%M:%S")],
        ["Name", data["name"]],
        ["Email", data["email"]],
        ["Mobile", data["mobile"]],
        ["Project Title", data["title"]],
        ["Amount", f"INR{data['amount']}"],
        ["Transaction ID", data["transaction_id"]],
        ["Status", data["status"].upper()],
    ]

    # 🎨 Status-based color
    status_color = colors.green if data["status"].upper() == "SUCCESS" else colors.red

    table = Table(table_data, colWidths=[150, 350])
    table_style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2980B9")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.lightgrey]),
    ])

    # ✅ Apply color to status cell
    for i, row in enumerate(table_data):
        if row[0] == "Status":
            table_style.add("BACKGROUND", (1, i), (1, i), status_color)
            table_style.add("TEXTCOLOR", (1, i), (1, i), colors.white)

    table.setStyle(table_style)
    table.wrapOn(c, width, height)
    table.drawOn(c, 40, y - 180)

    # ---------------- Terms & Conditions ----------------
    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, 100, "Terms & Conditions:")
    c.setFont("Helvetica", 9)
    c.drawString(50, 85, "• This is a computer-generated receipt. No signature required.")
    c.drawString(50, 72, "• Payment once made is non-refundable except under special cases.")
    c.drawString(50, 59, "• Cinevestor is operated by Vithal Visions Pvt. Ltd.")

    c.save()
    print(f"📄 PDF generated: {pdf_path}")
    return pdf_path



# ------------------ Schema ------------------
class SMEPayCallback(BaseModel):
    order_id: str
    transaction_id: str
    amount: float
    payment_status: str
    processed_at: str = None
    created_at: str = None


# ------------------ SMEPay Payment Callback ------------------
@app.post("/api/payment/callback")
async def payment_callback(callback_data: SMEPayCallback):
    """
    ✅ Handles SMEPay webhook callback after payment.
    ✅ Updates order in DB.
    ✅ Generates PDF receipt.
    ✅ Sends email to user for both SUCCESS and FAILED payments.
    """
    print(f"✅ Callback received for OrderID: {callback_data.order_id}")

    conn = get_db_connection()
    if not conn:
        return {"status": "error", "message": "Database connection failed"}

    try:
        cursor = conn.cursor()

        # 🔍 Fetch order info
        cursor.execute("""
            SELECT Username, UserID, Name, Email, Mobile, ProjectID, 	
ProjectTitle, Amount, OrderSlug
            FROM SMEPayOrders WHERE OrderID = ?
        """, (callback_data.order_id,))
        order = cursor.fetchone()

        if not order:
            return {"status": "error", "message": "Order not found"}

        username, userId, name, email, mobile, projectId, title, initial_amount, slug = order
        final_amount = float(callback_data.amount)

        # ✅ Update order details
        cursor.execute("""
            UPDATE SMEPayOrders
            SET PaymentStatus = ?, TransactionID = ?, Amount = ?
            WHERE OrderID = ?
        """, (callback_data.payment_status, callback_data.transaction_id, final_amount, callback_data.order_id))
        conn.commit()

        # ✅ Generate PDF Receipt
        pdf_path = generate_receipt_pdf({
            "name": name,
            "email": email,
            "mobile": mobile or "N/A",
            "title": title,
            "amount": final_amount,
            "transaction_id": callback_data.transaction_id,
            "status": callback_data.payment_status,
        })

        # ✅ Prepare Email
        subject_status = "Successful 🎉" if callback_data.payment_status.upper() == "SUCCESS" else "Failed ❌"
        subject = f"Payment {subject_status} - {title}"

        html_content = f"""
        <html><body style="font-family: Arial, sans-serif;">
            <p>Dear {name},</p>
            <p>Your payment for <b>{title}</b> was marked as 
            <b style="color:{'green' if callback_data.payment_status.upper() == 'SUCCESS' else 'red'};">
                {callback_data.payment_status.upper()}
            </b>.</p>
            <p><b>Transaction ID:</b> {callback_data.transaction_id}<br/>
               <b>Amount:</b> ₹{final_amount}</p>
            <p>Your official receipt is attached below.</p>
            <p>Warm regards,<br/>Cinevestor Team</p>
        </body></html>
        """

        # ✅ Compose Email
        msg = MIMEMultipart()
        msg["From"] = SMTP_USER
        msg["To"] = email
        msg["Subject"] = subject
        msg.attach(MIMEText(html_content, "html"))

        # Attach PDF
        with open(pdf_path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(pdf_path)}")
            msg.attach(part)

        # ✅ Send Email
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)

        print(f"📧 Email with receipt sent to {email} ({callback_data.payment_status})")

        return {
            "status": "success",
            "message": f"Payment {callback_data.payment_status.lower()}, receipt emailed to user."
        }

    except Exception as e:
        print(f"❌ Error in callback: {e}")
        conn.rollback()
        return {"status": "error", "message": str(e)}

    finally:
        if conn:
            conn.close()
            print("🔒 Database connection closed.")



@app.post("/api/contributions/confirm")
async def confirm_contribution(data: dict, background_tasks: BackgroundTasks):
    user_id = data.get("userId")
    amount = float(data.get("amount", 0))
    redeemed_amount = float(data.get("redeemedAmount", 0))  # get redeemed amount from frontend

    # Process contribution normally, save contribution record etc.
    # ...

    # Deduct redeemed wallet amount **in background** (async, non-blocking)
    if redeemed_amount > 0:
        background_tasks.add_task(deduct_wallet_after_payment, user_id, redeemed_amount)

    return {"message": "Contribution successful!", "redeemedAmountDeducted": redeemed_amount}




@app.get("/api/contributor/wallet")
def get_wallet_balance(userId: int):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT WalletBalance FROM dbo.ContributorUsers WHERE userId = ?", userId)
        result = cursor.fetchone()
        cursor.close()
        conn.close()

        if result:
            return {"WalletBalance": float(result[0])}
        else:
            return {"WalletBalance": 0.0}
    except Exception as e:
        print(f"❌ Error fetching wallet balance: {e}")
        return JSONResponse({"error": str(e)}, status_code=500)


CONN_STR = (
    f"DRIVER={DB_DRIVER};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_DATABASE};"
    f"UID={DB_USERNAME};"
    f"PWD={DB_PASSWORD};"
)

# ---------------- Redeem Wallet Endpoint ----------------
@app.post("/api/contributor/redeem")
async def redeem_wallet(data: dict):
    user_id = data.get("userId")
    if not user_id:
        raise HTTPException(status_code=400, detail="User ID required")

    try:
        conn = pyodbc.connect(CONN_STR)
        cursor = conn.cursor()

        # Get wallet balance
        cursor.execute("SELECT WalletBalance FROM ContributorUsers WHERE userId = ?", user_id)
        row = cursor.fetchone()
        if not row:
            conn.close()
            raise HTTPException(status_code=404, detail="User not found")

        wallet_balance = row[0] or 0
        conn.close()

        if wallet_balance <= 0:
            return {"message": "No wallet balance to redeem.", "redeemedAmount": 0}

        return {"message": f"₹{wallet_balance:.2f} can be applied to your next contribution.", "redeemedAmount": wallet_balance}

    except pyodbc.Error as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

async def deduct_wallet_after_payment(user_id: str, redeemed_amount: float):
    if redeemed_amount <= 0:
        return
    try:
        conn = pyodbc.connect(CONN_STR)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE ContributorUsers SET WalletBalance = WalletBalance - ? WHERE userId = ?",
            redeemed_amount, user_id
        )
        conn.commit()
        conn.close()
        print(f"Wallet deducted: ₹{redeemed_amount} for user {user_id}")
    except pyodbc.Error as e:
        print(f"Error deducting wallet after contribution: {str(e)}")

# -------------------------------
# 🎖 BADGE SYSTEM API
# -------------------------------


badge_router = APIRouter()

class BadgeAssignRequest(BaseModel):
    userId: int
    projectId: int
    tierName: str
    tierIcon: str
    profit: str
    amount: float

# --------------------------------------
# ✅ Assign Badge After Successful Payment
# --------------------------------------
@app.post("/api/badges/assign")
def assign_badge(request: BadgeAssignRequest):
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if badge already exists for this user & project
        cursor.execute("""
            SELECT BadgeID FROM ProjectBadges 
            WHERE UserID = ? AND ProjectID = ?
        """, (request.userId, request.projectId))

        existing = cursor.fetchone()

        if existing:
            # Update existing badge (latest tier)
            cursor.execute("""
                UPDATE ProjectBadges
                SET TierName = ?, TierIcon = ?, Profit = ?, Amount = ?, AssignedAt = GETDATE()
                WHERE UserID = ? AND ProjectID = ?
            """, (
                request.tierName,
                request.tierIcon,
                request.profit,
                request.amount,
                request.userId,
                request.projectId
            ))
        else:
            # Insert new badge
            cursor.execute("""
                INSERT INTO ProjectBadges (UserID, ProjectID, TierName, TierIcon, Profit, Amount, AssignedAt)
                VALUES (?, ?, ?, ?, ?, ?, GETDATE())
            """, (
                request.userId,
                request.projectId,
                request.tierName,
                request.tierIcon,
                request.profit,
                request.amount
            ))

        conn.commit()
        return {"message": "Badge assigned successfully!"}

    except Exception as e:
        print("❌ Badge assign error:", e)
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# --------------------------------------
# ✅ Get badges for a user FOR A PROJECT
# --------------------------------------
@app.get("/api/badges/user/{userId}/project/{projectId}")
def get_user_badges(userId: int, projectId: int):
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT TierName, TierIcon, Profit, Amount, AssignedAt
            FROM ProjectBadges
            WHERE UserID = ? AND ProjectID = ?
        """, (userId, projectId))

        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        badges = [dict(zip(columns, row)) for row in rows]

        return badges

    except Exception as e:
        print("❌ Fetch badge error:", e)
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if cursor: cursor.close()
        if conn: conn.close()


@app.get("/api/blog/slug/{slug}")
async def get_blog_by_slug(slug: str):
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # query = "SELECT * FROM dbo.BlogPosts WHERE slug = ?"
        # cursor.execute(query, (slug,))
        query = """
SELECT * FROM dbo.BlogPosts
WHERE slug = ? OR slug LIKE ?
"""
        cursor.execute(query, (slug, f"%{slug}"))
        
        row = cursor.fetchone()

        if not row:
            raise HTTPException(status_code=404, detail="Blog not found")

        columns = [col[0] for col in cursor.description]
        blog = dict(zip(columns, row))

        # Parse JSON fields safely
        for field in ["categories", "tags"]:
            if isinstance(blog.get(field), str):
                try:
                    blog[field] = json.loads(blog[field])
                except Exception:
                    blog[field] = []

        return blog

    finally:
        if conn:
            conn.close()

@app.get("/api/blog/id/{blog_id}")
async def get_blog_by_id(blog_id: int):
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = "SELECT * FROM dbo.BlogPosts WHERE id = ?"
        cursor.execute(query, (blog_id,))
        row = cursor.fetchone()

        if not row:
            raise HTTPException(status_code=404, detail="Blog not found")

        columns = [col[0] for col in cursor.description]
        blog = dict(zip(columns, row))

        for field in ["categories", "tags"]:
            if isinstance(blog.get(field), str):
                try:
                    blog[field] = json.loads(blog[field])
                except:
                    blog[field] = []

        return blog

    finally:
        if conn:
            conn.close()

from fastapi import HTTPException, Response
import base64

@app.api_route("/og/blog/{slug}.jpg", methods=["GET", "HEAD"])
def og_blog_image(slug: str):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT featuredImage FROM dbo.BlogPosts WHERE slug = ?",
        (slug,)
    )
    row = cursor.fetchone()

    if not row or not row[0]:
        raise HTTPException(status_code=404, detail="Image not found")

    base64_image = row[0]

    # Remove data:image/...;base64,
    if "," in base64_image:
        base64_image = base64_image.split(",", 1)[1]

    try:
        image_bytes = base64.b64decode(base64_image)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid base64")

    return Response(
        content=image_bytes,
        media_type="image/jpeg",
        headers={
            "Content-Length": str(len(image_bytes)),
            "Cache-Control": "public, max-age=86400",
        }
    )

            


# @app.get("/project/{project_id}", response_class=HTMLResponse)
# async def serve_project_with_meta(request: Request, project_id: str):
    # """
    # Intercepts /project/101
    # Fetches Project Title, BriefStory, and Poster Image from DB.
    # Injects into index.html for WhatsApp/Facebook Cards.
    # """
    # # Defaults
    # meta_title = "Cinevestor - Invest in Cinema"
    # meta_desc = "Join the revolution of film financing."
    # meta_image = "https://www.cinevestor.in/static/media/hero-placeholder.avif" 

    # if project_id:
    #     conn = None
    #     try:
    #         conn = get_db_connection()
    #         cursor = conn.cursor()
    #         # Fetch Title, Brief Story, and Posters (JSON)
    #         cursor.execute("SELECT Title, BriefStory, Posters FROM dbo.Projects WHERE ProjectID = ?", project_id)
    #         row = cursor.fetchone()
            
    #         if row:
    #             if row[0]: meta_title = row[0].replace('"', '&quot;')
    #             if row[1]: meta_desc = row[1].replace('"', '&quot;').replace('\n', ' ')[:200] + "..."
                
    #             # Parse Posters JSON safely
    #             if row[2]:
    #                 try:
    #                     posters = json.loads(row[2])
    #                     if isinstance(posters, list) and len(posters) > 0:
    #                         meta_image = posters[0] # Take the first poster as the share card
    #                 except:
    #                     pass # Keep default if JSON fails
                        
    #     except Exception as e:
    #         print(f"⚠️ Project Meta Injection Error: {e}")
    #     finally:
    #         if conn: conn.close()

    # # Read the React index.html
    # index_file_path = "build/index.html" 
    
    # try:
    #     with open(index_file_path, "r", encoding="utf-8") as f:
    #         html_content = f.read()
        
    #     # 1. Replace <title>
    #     html_content = re.sub(r'<title>.*?</title>', f'<title>{meta_title}</title>', html_content, flags=re.DOTALL)
        
    #     # 2. Inject Open Graph Tags (before </head>)
    #     og_tags = f"""
    #     <meta property="og:title" content="{meta_title}" />
    #     <meta property="og:description" content="{meta_desc}" />
    #     <meta property="og:image" content="{meta_image}" />
    #     <meta property="og:url" content="{str(request.url)}" />
    #     <meta property="og:type" content="website" />
    #     <meta name="twitter:card" content="summary_large_image" />
    #     <meta name="twitter:title" content="{meta_title}" />
    #     <meta name="twitter:description" content="{meta_desc}" />
    #     <meta name="twitter:image" content="{meta_image}" />
    #     """
    #     html_content = html_content.replace("</head>", f"{og_tags}</head>")
        
    #     return HTMLResponse(content=html_content, status_code=200)

    # except FileNotFoundError:
    #     return HTMLResponse(content=f"<h1>Error: index.html not found at {index_file_path}</h1>", status_code=500)

@app.get("/project/{full_path:path}", response_class=HTMLResponse)
async def serve_project_with_meta(request: Request, full_path: str):
    """
    Intercepts:
    /project/62
    /project/62/Dandaar
    /project/62/any-slug
    """

    import re, json, os
    from og_image_generator import generate_project_og_image

    # ---------------- DEFAULT META ----------------
    meta_title = "Cinevestor - Invest in Cinema"
    meta_desc = "Discover and support exclusive film projects on Cinevestor."
    meta_image = "https://www.cinevestor.in/static/media/hero-placeholder.avif"

    # ---------------- EXTRACT PROJECT ID ----------------
    parts = full_path.split("/")
    project_id = parts[0] if parts and parts[0].isdigit() else None

    # ---------------- DB FETCH ----------------
    if project_id:
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT Title, BriefStory FROM dbo.Projects WHERE ProjectID = ?",
                project_id
            )
            row = cursor.fetchone()

            if row:
                # -------- TITLE --------
                if row[0]:
                    meta_title = row[0].replace('"', '&quot;')

                # -------- CLEAN 1-LINE DESCRIPTION (STEP 2) --------
                if row[1]:
                    text = re.sub("<[^<]+?>", "", row[1])

                    lines = [
                        l.strip("•- \n\r\t")
                        for l in text.splitlines()
                        if l.strip()
                    ]

                    meta_desc = (
                        lines[0][:160]
                        if lines
                        else "Support this exclusive Cinevestor film project."
                    )

                # -------- OG IMAGE (FROM STEP 1) --------
                og_image_path = f"static/og/project_{project_id}.jpg"
                og_image_url = f"https://www.cinevestor.in/static/og/project_{project_id}.jpg"

                if not os.path.exists(og_image_path):
                    try:
                        poster_path = (
                            "static/og/CinevestorLogo-removebg-preview.f11560ec479bfbc82d34.png"
                        )

                        generate_project_og_image(
                            title=meta_title,
                            tagline=meta_desc,
                            poster_path=poster_path,
                            output_path=og_image_path
                        )
                    except Exception as e:
                        print("⚠️ OG image generation failed:", e)

                meta_image = og_image_url

        except Exception as e:
            print(f"⚠️ Project Meta Injection Error: {e}")
        finally:
            if conn:
                conn.close()

    # ---------------- LOAD REACT INDEX ----------------
    with open("build/index.html", "r", encoding="utf-8") as f:
        html_content = f.read()

    # Replace <title>
    html_content = re.sub(
        r"<title>.*?</title>",
        f"<title>{meta_title}</title>",
        html_content,
        flags=re.DOTALL
    )

    # ---------------- INJECT OG TAGS ----------------
    og_tags = f"""
<meta property="og:title" content="{meta_title}" />
<meta property="og:description" content="{meta_desc}" />
<meta property="og:image" content="{meta_image}" />
<meta property="og:image:secure_url" content="{meta_image}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{request.url}" />

<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{meta_title}" />
<meta name="twitter:description" content="{meta_desc}" />
<meta name="twitter:image" content="{meta_image}" />
"""

    html_content = html_content.replace("</head>", f"{og_tags}</head>")

    return HTMLResponse(content=html_content, status_code=200)


# -------------------------------
# 🎖 BADGE SYSTEM API
# -------------------------------


badge_router = APIRouter()

class BadgeAssignRequest(BaseModel):
    userId: int
    projectId: int
    tierName: str
    tierIcon: str
    profit: str
    amount: float

# --------------------------------------
# ✅ Assign Badge After Successful Payment
# --------------------------------------
@app.post("/api/badges/assign")
def assign_badge(request: BadgeAssignRequest):
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if badge already exists for this user & project
        cursor.execute("""
            SELECT BadgeID FROM ProjectBadges 
            WHERE UserID = ? AND ProjectID = ?
        """, (request.userId, request.projectId))

        existing = cursor.fetchone()

        if existing:
            # Update existing badge (latest tier)
            cursor.execute("""
                UPDATE ProjectBadges
                SET TierName = ?, TierIcon = ?, Profit = ?, Amount = ?, AssignedAt = GETDATE()
                WHERE UserID = ? AND ProjectID = ?
            """, (
                request.tierName,
                request.tierIcon,
                request.profit,
                request.amount,
                request.userId,
                request.projectId
            ))
        else:
            # Insert new badge
            cursor.execute("""
                INSERT INTO ProjectBadges (UserID, ProjectID, TierName, TierIcon, Profit, Amount, AssignedAt)
                VALUES (?, ?, ?, ?, ?, ?, GETDATE())
            """, (
                request.userId,
                request.projectId,
                request.tierName,
                request.tierIcon,
                request.profit,
                request.amount
            ))

        conn.commit()
        return {"message": "Badge assigned successfully!"}

    except Exception as e:
        print("❌ Badge assign error:", e)
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if cursor: cursor.close()
        if conn: conn.close()

# --------------------------------------
# ✅ Get badges for a user FOR A PROJECT
# --------------------------------------
@app.get("/api/badges/user/{userId}/project/{projectId}")
def get_user_badges(userId: int, projectId: int):
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT TierName, TierIcon, Profit, Amount, AssignedAt
            FROM ProjectBadges
            WHERE UserID = ? AND ProjectID = ?
        """, (userId, projectId))

        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        badges = [dict(zip(columns, row)) for row in rows]

        return badges

    except Exception as e:
        print("❌ Fetch badge error:", e)
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ------------------ Check Top 100 Contributor ------------------
@app.get("/api/top100-status/{user_id}")
def check_top_100_contributor(user_id: str):
    """
    Check if a user is in the Top 100 contributors based on total successful contribution amount.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # 1️⃣ Rank users by total successful contributions
        cursor.execute("""
            SELECT UserID, SUM(Amount) AS TotalAmount
            FROM SMEPayOrders
            WHERE PaymentStatus = 'SUCCESS'
            GROUP BY UserID
            ORDER BY TotalAmount DESC
        """)

        rows = cursor.fetchall()
        if not rows:
            return {"isTop100": False, "rank": None, "total": 0}

        # 2️⃣ Find this user's rank
        user_rank = None
        for index, row in enumerate(rows, start=1):
            if str(row[0]) == str(user_id):
                user_rank = index
                break

        if user_rank and user_rank <= 10:
            return {"isTop100": True, "rank": user_rank, "total": len(rows)}
        else:
            return {"isTop100": False, "rank": user_rank, "total": len(rows)}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()



@app.get("/api/contracts/{user_id}")
def get_contracts(user_id: str):
    """
    ✅ Fetch contracts from dbo.SMEPayOrders for a specific user.
    Only includes successful payment orders.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            SELECT 
                CONVERT(VARCHAR(30), o.CreatedAt, 120) AS FormattedCreatedAt,
                o.Amount,
                o.ProjectID,
                o.TransactionID,
                p.profitPlan,
                p.timeline,
                p.title,
                o.Name,
                o.Email,
                o.Mobile,
                o.PaymentStatus  -- ✅ Correct column name
            FROM dbo.SMEPayOrders AS o
            LEFT JOIN dbo.Projects AS p ON TRY_CONVERT(INT, o.ProjectID) = p.ProjectID
            WHERE o.UserId = ? AND o.PaymentStatus = 'SUCCESS'
            ORDER BY o.CreatedAt DESC
        """

        cursor.execute(query, (user_id,))
        rows = cursor.fetchall()

        contracts = []
        for row in rows:
            contracts.append({
                "createdAt": row[0],
                "amount": float(row[1] or 0),
                "projectId": row[2],
                "transactionId": row[3],
                "profitPlan": row[4],
                "timeline": row[5],
                "title": row[6],
                "name": row[7],
                "email": row[8],
                "mobile": row[9],
                "paymentStatus": row[10] or "PENDING"
            })

        return {"contracts": contracts}

    except Exception as e:
        print(f"❌ Error fetching contracts: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()


# ✅ Request model
class ContractCheckRequest(BaseModel):
    transactionId: str
    userId: Union[str, int]   # ✅ accepts both string and integer

# ✅ API endpoint to check contract signing status
@app.post("/api/contracts/check-signed")
def check_contract_signed(req: ContractCheckRequest):
    """
    Checks if a given TransactionID and UserID exist in the Contracts table.
    Returns contract_signed = True if exists, else False.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            SELECT COUNT(*) 
            FROM Contracts
            WHERE TransactionID = ? AND UserId = ?
        """
        cursor.execute(query, (req.transactionId, req.userId))
        count = cursor.fetchone()[0]
        conn.close()

        return {"contract_signed": count > 0}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ✅ Request model
class DocumentRequest(BaseModel):
    transactionId: str
    userId: Union[str, int]   # ✅ accepts both string and integer

# ✅ Response model
class DocumentResponse(BaseModel):
    document_id: str
    transactionId: str
    userId: Union[str, int]   # ✅ accepts both string and integer

# ---------------------- API Endpoint ----------------------
@app.post("/api/contracts/get-document-id", response_model=DocumentResponse)
def get_contract_document(req: DocumentRequest):
    """
    Fetches DigioDocumentID, TransactionID, and userId from Contracts table.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            SELECT DigioDocumentID, TransactionID, userId
            FROM Contracts
            WHERE TransactionID = ? AND userId = ?
        """
        cursor.execute(query, (req.transactionId, req.userId))
        row = cursor.fetchone()

        if not row:
            raise HTTPException(
                status_code=404,
                detail="No contract found for given TransactionID and userId"
            )

        return {
            "document_id": row[0],
            "transactionId": row[1],
            "userId": row[2]
        }

    except Exception as e:
        print(f"❌ Error fetching document ID: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

    finally:
        if conn:
            conn.close()






@app.get("/api/contract/{transaction_id}")
def get_contract_by_transaction(transaction_id: str):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT 
                cth.TransactionID,
                cth.ProjectID,
                p.title,
                p.profitPlan,
                p.timeline,
                cth.Amount,
                cth.Name,
                cth.Email,
                cth.Mobile,
                CONVERT(VARCHAR(30), cth.CallbackCreatedAt, 120)
            FROM ContributionsTransactionHistory AS cth
            INNER JOIN Projects AS p ON cth.ProjectID = p.ProjectID
            WHERE cth.TransactionID = ?
        """
        cursor.execute(query, (transaction_id,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            raise HTTPException(status_code=404, detail="Contract not found")

        # Build contract detail JSON
        return {
            "transactionId": row[0],
            "projectId": row[1],
            "title": row[2],
            "profitPlan": row[3],
            "timeline": row[4],
            "amount": row[5],
            "name": row[6],
            "email": row[7],
            "mobile": row[8],
            "callbackCreatedAt": row[9],
            "contractText": f"""
Contribution Agreement

Transaction ID: {row[0]}
Project ID: {row[1]}
Project Title: {row[2]}
Amount: ₹{row[5]}
Contributor: {row[6]} ({row[7]})
Profit Plan: {row[3]}
Timeline: {row[4]}
Mobile: {row[8]}
Date: {row[9]}
"""
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class SignRequest(BaseModel):
    name: str
    email: str
    userId: int
    transactionId: str  # 👈 Added this


coordinates = {
    "0": {
        "1": [
            {"llx": 168.9795918367347,  "lly": 572.9066691380907,  "urx": 313.7142857142857,  "ury": 585.7889675625578}, 

            {"llx": 175.59183673469389, "lly": 361.97895829471736, "urx": 364.408166530614, "ury": 375.12724374420765},

            {"llx": 189.55102040816325, "lly": 347.0966598702502,  "urx": 382.0408163265306,  "ury": 360.51093234476366}, 

            {"llx": 167.51020408163265, "lly": 329.41640037071363, "urx": 335.0204081632653,  "ury": 342.0966598702502}, 

            {"llx": 198.3673469387755,  "lly": 311.8000889712697,  "urx": 347.51020408163265, "ury": 327.21436144578314}, 

            {"llx": 179.79591836734693, "lly": 298.1198294717331,  "urx": 356.1224489795918,  "ury": 311.33206302131606}, 

            {"llx": 235.83673469387753, "lly": 283.7055569972197,  "urx": 373.2244897959183,  "ury": 297.65180352177947}, 

            {"llx": 245.59183673469386, "lly": 265.5572715477294,  "urx": 374.89795918367344, "ury": 280.237531047266}, 

            {"llx": 290.2040816326531,  "lly": 250.40898609823913, "urx": 429.795918367347,   "ury": 263.82325857275254}, 

            {"llx": 220.40816326530611, "lly": 234.52668767377202, "urx": 351.9183673469388,  "ury": 248.14299907321595}, 

            {"llx": 204.7142857142857,  "lly": 209.7083373493976,  "urx": 340.63265306122446, "ury": 225.85662279888786} 
        ],
        "2": [ 
            {"llx": 424.44897959183675, "lly": 460.27274884151984, "urx": 530.9795918367347, "ury": 474.21899536607964},
            {"llx": 326,                "lly": 234.930765523633,   "urx": 411.2244897959184, "ury": 249.61102502316962}
        ],
        "6": [ 
            {"llx": 108.40408163265306, "lly": 167.13558480074144, "urx": 242.11836734693878, "ury": 184.01788322520855}
        ],
        "7": [ 
            {"llx": 169.7142857142857,  "lly": 591.863110287303,   "urx": 288,               "ury": 610.2134346617238}
        ]
    }
}

# ---------- Field mapping (order-sensitive) ----------
# The order in these lists must match the order of coordinates array for that page.
field_map = {
    # page '1' coordinates array => these fields in the same order
    "1": [
        "agreement_date",      # coords[0]
        "full_name",           # coords[1]
        "aadhaar_no",          # coords[2]
        "pan_no",              # coords[3]
        "email",               # coords[4]
        "mobile",              # coords[5]
        "bank_details",        # coords[6]
        "contribution_amount", # coords[7]
        "project_name",        # coords[8]
        "project_start",       # coords[9]
        "transaction_id"       # coords[10]
    ],
    "2": ["project_name", "contribution_amount"],
    "6": ["full_name"],
    "7": ["project_name"]
}

# ---------- Helper to draw text into a rectangle (wrap / shrink font / truncate) ----------
def draw_text_in_box(canv, text, llx, lly, urx, ury, font_name="Helvetica", font_size=10, min_font_size=6):
    if text is None:
        return False
    text = str(text).strip()
    if text == "":
        # nothing to draw
        return False

    max_w = float(urx) - float(llx)
    max_h = float(ury) - float(lly)
    if max_w <= 0 or max_h <= 0:
        return False

    # try to wrap lines at current font_size
    def wrapped_lines(txt, fsize):
        words = txt.split()
        lines = []
        cur = ""
        for w in words:
            test = (cur + " " + w).strip() if cur else w
            if pdfmetrics.stringWidth(test, font_name, fsize) <= max_w:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                # check if single word too big -> try to chop it
                if pdfmetrics.stringWidth(w, font_name, fsize) > max_w:
                    # chop long word roughly to fit
                    clipped = w
                    while clipped and pdfmetrics.stringWidth(clipped + "…", font_name, fsize) > max_w:
                        clipped = clipped[:-1]
                    lines.append((clipped + "…") if clipped else "…")
                    cur = ""
                else:
                    cur = w
        if cur:
            lines.append(cur)
        return lines

    fsize = font_size
    line_height = lambda s: s * 1.15
    lines = wrapped_lines(text, fsize)
    max_lines = max(1, int(math.floor(max_h / line_height(fsize))))

    # if lines exceed capacity, try to shrink font
    while len(lines) > max_lines and fsize > min_font_size:
        fsize -= 0.5
        lines = wrapped_lines(text, fsize)
        max_lines = max(1, int(math.floor(max_h / line_height(fsize))))

    # if still too many lines, truncate last line with ellipsis
    if len(lines) > max_lines:
        allowed = max_lines
        last = lines[allowed-1]
        # truncate last to fit
        while pdfmetrics.stringWidth(last + "…", font_name, fsize) > max_w and len(last) > 0:
            last = last[:-1]
        lines = lines[:allowed-1] + [last + "…"]

    # draw lines from top of box down
    canv.setFont(font_name, fsize)
    top_y = float(ury) - fsize   # small offset so text doesn't touch top border
    cur_y = top_y
    for ln in lines:
        if cur_y < float(lly):  # no more vertical space
            break
        canv.drawString(float(llx), cur_y, ln)
        cur_y -= line_height(fsize)
    return True

# ---------- Main fill_pdf function ----------
def fill_pdf(data: dict,
             template_path=r"C:\Cinevestor\UpdatedContributor\backend\Docs\CINEVESTOR INDIVIDUAL CONTRIBUTOR AGREEMENT.pdf",
             coords_mapping=coordinates,
             page_field_map=field_map,
             coords_origin="pdf"   # "pdf" = bottom-left origin (ReportLab), "top" = top-left origin (some extractors)
            ) -> bytes:

    # load template to know page count and page sizes
    template_pdf = PdfReader(open(template_path, "rb"))
    num_pages = len(template_pdf.pages)
    # create packet for overlay
    packet = BytesIO()

    # start canvas with first page size (we will setPageSize for each subsequent page)
    first_page_box = template_pdf.pages[0].mediabox
    page_w = float(first_page_box.width)
    page_h = float(first_page_box.height)
    can = canvas.Canvas(packet, pagesize=(page_w, page_h))
    can.setFont("Helvetica", 10)

    # top-level file key in your JSON is "0" (keeps compatibility with your JSON)
    file_coords = coords_mapping.get("0", {})

    # iterate through every template page index and produce an overlay page (keeps indexes aligned)
    for p_index in range(num_pages):
        # ensure canvas page size matches template page
        page_box = template_pdf.pages[p_index].mediabox
        page_w = float(page_box.width)
        page_h = float(page_box.height)
        can.setPageSize((page_w, page_h))

        page_key = str(p_index + 1)   # your JSON uses 1-based page keys ("1","2",...)
        coords_list = file_coords.get(page_key, [])

        # get field name order for this page (if present)
        fields_for_page = page_field_map.get(page_key, [])

        # draw each coordinate box on this overlay page
        for i, coord in enumerate(coords_list):
            llx = float(coord.get("llx", 0))
            lly = float(coord.get("lly", 0))
            urx = float(coord.get("urx", llx + 50))
            ury = float(coord.get("ury", lly + 12))

            # convert coordinate origin if needed
            if coords_origin == "top":
                # if coordinates are top-left based (y increases downward),
                # convert to ReportLab coordinates (origin bottom-left)
                draw_llx = llx
                # map top-left (ury is top y) => baseline y = page_height - ury
                baseline_ll_y = page_h - ury
                draw_lly = baseline_ll_y
                draw_urx = urx
                draw_ury = page_h - lly  # top of box
            else:
                # assume coordinates are already PDF bottom-left origin (ReportLab)
                draw_llx = llx
                draw_lly = lly
                draw_urx = urx
                draw_ury = ury

            # determine which data field should fill this coordinate
            field_name = fields_for_page[i] if i < len(fields_for_page) else None

            if field_name == "agreement_date":
                value = datetime.datetime.now().strftime("%d-%m-%Y")
            elif field_name:
                # get value from data; if missing -> empty string (won't draw anything)
                value = data.get(field_name, "")
            else:
                # no mapping for this coordinate -> skip (keeps overlay clean)
                value = ""

            # draw if value non-empty (you can change to draw placeholders like " " if desired)
            if str(value).strip():
                draw_text_in_box(can, value, draw_llx, draw_lly, draw_urx, draw_ury,
                                 font_name="Helvetica", font_size=10, min_font_size=6)

        # finish this overlay page
        can.showPage()

    # finalize overlay
    can.save()
    packet.seek(0)
    overlay_pdf = PdfReader(packet)

    # merge overlays onto template pages (overlay and template pages have same count)
    output_pdf = PdfWriter()
    for i in range(num_pages):
        tpl_page = template_pdf.pages[i]
        if i < len(overlay_pdf.pages):
            # merge (this writes overlay text over the template)
            tpl_page.merge_page(overlay_pdf.pages[i])
        output_pdf.add_page(tpl_page)

    output_stream = BytesIO()
    output_pdf.write(output_stream)
    output_stream.seek(0)
    return output_stream.read()

# ✅ Updated request model
@app.post("/api/contracts/sign")
def sign_contract(req: SignRequest):
    """
    Initiates a contract for a user AFTER verifying KYC status.
    Uses the specific transactionId selected by the user.
    """
    conn = None
    try:
        conn = get_db_connection()

        # --- 1️⃣ Check KYC Verification ---
        print(f"Checking KYC status for user {req.userId} before manual signing.")
        kyc_cursor = conn.cursor()
        kyc_check_query = """
            SELECT TOP 1 kycStatus
            FROM [dbo].[KycRecords]
            WHERE userId = ? AND kycStatus = 'approved'
        """
        kyc_cursor.execute(kyc_check_query, req.userId)
        kyc_record = kyc_cursor.fetchone()
        kyc_cursor.close()

        if not kyc_record:
            print(f"⚠️ KYC check FAILED for user {req.userId}. Returning kyc_required response.")
            return JSONResponse(
                status_code=200,
                content={
                    "kyc_required": True,
                    "message": "KYC verification is not complete. Please complete your KYC to sign the contract."
                }
            )

        print(f"✅ KYC check PASSED for user {req.userId}. Proceeding with contract generation.")

        # --- 2️⃣ Fetch specific transaction for contract ---
        contract_cursor = conn.cursor()


        query = """
        SELECT TOP 1
            CONVERT(VARCHAR(30), cth.CreatedAt, 120) AS FormattedCreatedAt,
            cth.Amount, cth.ProjectID, cth.TransactionID,
            p.profitPlan, p.timeline, p.title,
            kyc.aadhaarVerifiedName AS Name,
            kyc.aadhaarMaskedId AS AadhaarNo,
            kyc.panNumber AS PANNo,
            CONCAT(kyc.bankAccNumber, ' / ', kyc.bankAccIFSC) AS BankDetails,
            cth.Email, cth.Mobile,
            '' AS ProjectEnd
        FROM SMEPayOrders AS cth
        INNER JOIN Projects AS p ON cth.ProjectID = p.ProjectID
        INNER JOIN KycRecords AS kyc ON cth.UserId = kyc.UserId
        WHERE cth.UserId = ? 
            AND cth.TransactionID = ? 
            AND cth.PaymentStatus = 'SUCCESS'
            AND kyc.kycStatus = 'approved'
        """
        
        contract_cursor.execute(query, (req.userId, req.transactionId))
        row = contract_cursor.fetchone()
        contract_cursor.close()

        if not row:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No successful transaction found for TransactionID {req.transactionId}."
            )

        user_email_for_contract = row.Email or req.email
        if user_email_for_contract != req.email:
            print(f"⚠️ Using transaction email ({user_email_for_contract}) instead of request email ({req.email}).")

        # --- 3️⃣ Prepare PDF Data ---
        user_data = {
            "full_name": row.Name,
            "aadhaar_no": row.AadhaarNo,
            "pan_no": row.PANNo,
            "email": user_email_for_contract,
            "mobile": row.Mobile,
            "bank_details": row.BankDetails,
            "contribution_amount": row.Amount,
            "project_name": row.title,
            "project_start": row.timeline,
            "transaction_id": row.TransactionID,
        }

        print(f"🧾 Filling PDF for user {req.userId}, transaction {row.TransactionID}")
        pdf_bytes = fill_pdf(user_data)
        pdf_base64 = base64.b64encode(pdf_bytes).decode()
        print("✅ PDF generated and encoded successfully.")

        # --- 4️⃣ Prepare Digio payload ---
        payload = {
            "signers": [
                {"identifier": user_email_for_contract, "reason": "Agreement", "sign_type": "electronic"},
                {"identifier": "legal@cinevestor.in", "reason": "Company Approval", "sign_type": "electronic"}
            ],
            # "expire_in_days": 90,
            "file_name": f"CinevestorContract_{row.TransactionID}.pdf",
            "file_data": pdf_base64,
            "expire_in_days": 90,
            "display_on_page": "custom",
            "include_authentication_url": "true",
            "sign_coordinates": {
            # "expire_in_days": 90,
            # "display_on_page": "custom",
            # "include_authentication_url": "true",
            # "comment": "Read the message",
            # "file_name": "CinevestorContract.pdf",
                user_email_for_contract: {
                    "1": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "2": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "3": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "4": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "5": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "6": [
                        {"llx": 34, "lly": 49, "urx": 174, "ury": 89},
                        # {"llx": 125, "lly": 244, "urx": 265, "ury": 284}
                        {
                            "llx": 126.72727272727272,
                            "lly": 291.4854348382717,
                            "urx": 266.7197008999911,
                            "ury": 331.4809756097561
                        }
                    ],
                    "7": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "8": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "9": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "10": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "11": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "12": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "13": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "14": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "15": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "16": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "17": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "18": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "19": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                    "20": [{"llx": 34, "lly": 49, "urx": 174, "ury": 89}],
                },
                "legal@cinevestor.in": {
                    "1": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "2": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "3": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "4": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "5": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "6": [
                        # {"llx": 125, "lly": 339, "urx": 265, "ury": 379},
                        {
                            "llx": 126.72727272727272,
                            "lly": 207.2629958138815,
                            "urx": 266.7197008999911,
                            "ury": 247.25853658536587
                        },
                        {"llx": 458, "lly": 54, "urx": 598, "ury": 94}
                    ],
                    "7": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "8": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "9": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "10": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "11": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "12": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "13": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "14": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "15": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "16": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "17": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "18": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "19": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                    "20": [{"llx": 458, "lly": 54, "urx": 598, "ury": 94}],
                }
            },


            "send_sign_link": "true",
            "sequential": "true",
            "notify_signers": "true"
        }

        # --- 5️⃣ Send to Digio ---
        print(f"📤 Sending contract to Digio for user {req.userId}")
        headers = {"Authorization": AUTH_HEADER, "Content-Type": "application/json"}
        response = requests.post(DIGIO_UPLOAD_URL, json=payload, headers=headers, timeout=30)
        response.raise_for_status()

        digio_response = response.json()
        digio_doc_id = digio_response.get("id") or digio_response.get("document_id")
        print(f"✅ Digio upload successful. Document ID: {digio_doc_id}")

        # --- 6️⃣ Save contract in dbo.Contracts ---
        insert_query = """
        INSERT INTO dbo.Contracts 
            (ContractName, CreatedAt, DocumentBase64, DigioDocumentID, TransactionID, UserId)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        cursor = conn.cursor()
        cursor.execute(
            insert_query,
            (
                f"Contract for {row.title}",
                dt.utcnow(),
                pdf_base64,
                digio_doc_id,
                row.TransactionID,
                req.userId,
            ),
        )
        conn.commit()
        cursor.close()
        print("✅ Contract details saved in dbo.Contracts table successfully.")

        # --- 7️⃣ Return Response ---
        digio_response["kyc_required"] = False
        digio_response["status"] = "success"
        digio_response["message"] = "Contract sent to Digio and saved successfully."
        digio_response["transaction_id"] = row.TransactionID
        digio_response["user_id"] = req.userId
        return digio_response

    except HTTPException as e:
        raise e
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Network/Digio error: {req_err}")
        raise HTTPException(status_code=500, detail=f"Network error calling Digio: {req_err}")
    except pyodbc.Error as db_err:
        db_msg = db_err.args[1] if len(db_err.args) > 1 else str(db_err)
        raise HTTPException(status_code=500, detail=f"Database error: {db_msg}")
    except Exception as e:
        print(f"❌ General error in sign_contract: {e}")
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")
    finally:
        if conn:
            try:
                conn.close()
                print("Connection closed successfully.")
            except Exception as close_err:
                print(f"Error closing connection in sign_contract: {close_err}")


# ✅ Replace with your actual Digio credentials
DIGIO_USERNAME = "ACK250702125617236HWVH67EEW9MSKT"
DIGIO_PASSWORD = "92KPC4Y4OOHIAFIHJVO2TSAW7WRCV48O"

@app.get("/api/download-document")
def download_document(document_id: str = Query(..., description="Document ID from Digio")):
    """
    Downloads the signed document from Digio using document_id
    and returns it as a PDF file.
    """
    url = f"https://ext.digio.in:444/v2/client/document/download?document_id={document_id}"

    try:
        response = requests.get(
            url,
            auth=HTTPBasicAuth(DIGIO_USERNAME, DIGIO_PASSWORD),
            stream=True
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"{response.status_code}: Failed to download document: {response.text}"
            )

        return StreamingResponse(
            response.iter_content(chunk_size=1024),
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename={document_id}.pdf"
            }
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/contracts/view/{transaction_id}")
def view_contract(transaction_id: str):
    """
    Fetch contract PDF (Base64) from dbo.Contracts by transaction_id.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # ✅ Clean query (handles string ID safely)
        cursor.execute("""
            SELECT TOP 1 DocumentBase64
            FROM dbo.Contracts
            WHERE TransactionID = ?
        """, transaction_id)

        row = cursor.fetchone()

        if not row or not row[0]:
            raise HTTPException(status_code=404, detail="Contract not found")

        return {
            "transaction_id": transaction_id,
            "pdf_base64": row[0],
        }

    except HTTPException:
        raise  # re-raise 404 cleanly
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching contract: {str(e)}")

    finally:
        if conn:
            conn.close()


# ✅ UPDATED SIGNUP ENDPOINT USING YOUR COLUMN NAMES
@app.post("/api/contributor-signup")
async def contributor_signup(
    firstname: str = Form(...),
    lastname: str = Form(...),
    email: str = Form(...),
    mobilenumber: str = Form(...),
    username: str = Form(...),
    password: str = Form(...),
    terms: bool = Form(...),
    referralCode: Optional[str] = Form(None)
):
    conn = get_db_connection()
    cursor = conn.cursor()
    REFERRAL_BONUS_AMOUNT = 50.00  # ₹50 bonus

    try:
        # ✅ Check if user already exists
        cursor.execute(
            "SELECT COUNT(*) FROM dbo.ContributorUsers WHERE email = ? OR username = ?",
            email,
            username
        )
        if cursor.fetchone()[0] > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email or username already exists."
            )

        # ✅ Generate a unique referral code
        # new_user_referral_code = generate_referral_code(conn, cursor)
        # NEW (working)
        new_user_referral_code = generate_referral_code_from_username(username, cursor, length=10)


        # ✅ Handle referral logic
        referred_by_code = referralCode.strip().upper() if referralCode else None
        referrer_id = None
        new_user_credit = 0.00

        if referred_by_code:
            cursor.execute(
                "SELECT userId FROM dbo.ContributorUsers WHERE ReferralCode = ?",
                referred_by_code
            )
            referrer_record = cursor.fetchone()
            if referrer_record:
                referrer_id = referrer_record[0]
                new_user_credit = REFERRAL_BONUS_AMOUNT
                print(f"✅ Referral match found. Referrer ID: {referrer_id}")
            else:
                print("⚠️ Invalid referral code provided. Proceeding without bonus.")
                referred_by_code = None

        # ✅ Insert new user (no manual userId)
        insert_query = """
            INSERT INTO dbo.ContributorUsers
    (firstname, lastname, email, mobilenumber, username, password,
     termsAccepted, createdAt, ReferralCode, ReferredBy, WalletBalance, ReferralBonus)
    OUTPUT INSERTED.userId
    VALUES (?, ?, ?, ?, ?, ?, ?, GETDATE(), ?, ?, ?, ?)
        """
        cursor.execute(
    insert_query,
    firstname,
    lastname,
    email,
    mobilenumber,
    username,
    password,
    terms,
    new_user_referral_code,
    referred_by_code,
    new_user_credit,
    new_user_credit
)
        
        # ✅ Get the new user's auto-generated userId
        cursor.execute("SELECT SCOPE_IDENTITY()")
        # new_user_id = int(cursor.fetchone()[0])
        new_user_id = cursor.fetchone()[0]
        print(f"✅ New user ID inserted: {new_user_id}")

        # ✅ Credit referrer if applicable
        if referrer_id:
            cursor.execute(
                """
                UPDATE dbo.ContributorUsers
                SET WalletBalance = WalletBalance + ?, ReferralBonus = ReferralBonus + ?
                WHERE userId = ?
                """,
                REFERRAL_BONUS_AMOUNT,
                REFERRAL_BONUS_AMOUNT,
                referrer_id
            )
            print(f"✅ Credited ₹{REFERRAL_BONUS_AMOUNT} to referrer {referrer_id}")

        conn.commit()

        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "detail": "User created successfully!",
                "userId": new_user_id,
                "referralCode": new_user_referral_code,
                "walletBonusApplied": new_user_credit > 0
            }
        )

    except pyodbc.Error as db_err:
        conn.rollback()
        db_msg = db_err.args[1] if len(db_err.args) > 1 else str(db_err)
        print(f"❌ Database error: {db_msg}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Database Error: {db_msg}")
    except Exception as e:
        conn.rollback()
        print(f"❌ General error in signup: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Something went wrong during signup.")
    finally:
        if conn:
            conn.close()


# ✅ REFERRAL SYSTEM HELPER FUNCTION: USERNAME-BASED
def generate_referral_code_from_username(username, cursor, length=10):
    """
    Generates a referral code based on the full username:
    - Uses entire username in uppercase (truncated if too long)
    - Appends random alphanumeric characters to reach desired length
    - Ensures uniqueness in the database
    """
    username_upper = username.upper()
    
    # Limit the username part to leave space for random characters
    max_username_len = max(1, length - 3)  # at least 1 char for username
    username_part = username_upper[:max_username_len]

    alphabet = string.ascii_uppercase + string.digits

    while True:
        # Fill remaining length with random characters
        random_part = ''.join(secrets.choice(alphabet) for _ in range(length - len(username_part)))
        code = username_part + random_part

        # ✅ Check uniqueness in DB
        cursor.execute("SELECT COUNT(*) FROM dbo.ContributorUsers WHERE ReferralCode = ?", code)
        if cursor.fetchone()[0] == 0:
            return code




# ------------------ FETCH USER PROFILE (WITH REFERRAL) ------------------
@app.get("/api/user-profile")
def get_user_profile(email: str = Query(..., description="Email of the user to fetch.")):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = """
        SELECT
            u.firstname, u.lastname, u.email, u.username, u.phone, u.bio, u.photoUrl,
            u.referralCode,  -- ✅ Referral code from ContributorUsers table
            k.aadhaarMaskedId, k.aadhaarVerifiedName, k.panNumber, k.fullResponseJSON
        FROM dbo.ContributorUsers u
        LEFT JOIN dbo.KycRecords k ON CAST(u.phone AS VARCHAR) = CAST(k.MobileNumber AS VARCHAR)
        WHERE u.email = ?
        """
        cursor.execute(query, email)
        user = cursor.fetchone()
        
        if user:
            (
                firstname, lastname, email, username, phone, bio, photoUrl,
                referralCode, adharnumber, adharname, pan, full_response_json
            ) = user[:12]

            address, bank = extract_kyc_details(full_response_json)
            phone_str = str(int(phone)) if phone else ""

            user_data = {
                "firstname": firstname,
                "lastname": lastname,
                "email": email,
                "username": username,
                "phone": phone_str,
                "bio": bio,
                "photoUrl": photoUrl,
                "referralCode": referralCode or "",  # ✅ Include referral code
                "adharnumber": adharnumber or "N/A",
                "adharname": adharname or "N/A",
                "pan": pan or "N/A",
                "address": address,
                "bank": bank,
            }
            return {"message": "User profile and KYC fetched successfully", "user": user_data}
        else:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found.")
    finally:
        if conn:
            conn.close()

@app.post("/api/contributor-login")
def contributor_login(
    username: str = Form(...),
    password: str = Form(...)
    ):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # Match username & password directly (plain text)
        query = """
        SELECT userId, firstname, lastname, email, username, createdAt 
        FROM dbo.ContributorUsers
        WHERE username = ? AND password = ?
        """
        cursor.execute(query, username, password)
        user = cursor.fetchone()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )

        user_data = {
            "userId": str(user[0]),
            "firstname": user[1],
            "lastname": user[2],
            "email": user[3],
            "username": user[4],
            "createdAt": str(user[5]),
        }
        return {"message": "✅ Login successful", "user": user_data}

    except Exception as e:
        print(f"❌ Login error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred during login."
        )
    finally:
        conn.close()

class ChangePasswordRequest(BaseModel):
    email: str
    currentPassword: str
    newPassword: str


@app.post("/api/user-profile/change-password")
def change_password(data: ChangePasswordRequest):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # 1️⃣ Fetch existing password
        cursor.execute("SELECT password FROM dbo.ContributorUsers WHERE email = ?", data.email)
        user_row = cursor.fetchone()

        if not user_row:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found.")

        stored_password = user_row[0]

        # 2️⃣ Compare plain passwords directly
        if data.currentPassword != stored_password:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, detail="Incorrect current password.")

        # 3️⃣ Update new plain text password
        cursor.execute(
            "UPDATE dbo.ContributorUsers SET password = ? WHERE email = ?",
            (data.newPassword, data.email)
        )
        conn.commit()

        return {"message": "✅ Password changed successfully."}

    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Password change error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while changing password."
        )
    finally:
        if conn:
            conn.close()


# ------------------ ADD STATIC FILES CONFIGURATION ------------------
# 2. Define the directory where static files (like images) are stored
STATIC_DIR = "static"
IMAGES_DIR = os.path.join(STATIC_DIR, "images")

# Ensure the directories exist
os.makedirs(IMAGES_DIR, exist_ok=True)

# 3. Mount the static directory to the URL path /static
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

class UserProfileUpdate(BaseModel):
    email: str
    phone: Optional[str] = None
    bio: Optional[str] = None
    photoUrl: Optional[str] = None
# Pydantic Model for Profile Update
class UserProfileUpdate(BaseModel):
    email: str
    phone: Optional[str] = None
    bio: Optional[str] = None
    photoUrl: Optional[str] = None

# --- HELPER FUNCTION: EXTRACT KYC DETAILS FROM JSON ---
def extract_kyc_details(full_response_json):
    """Parses the fullResponseJSON string to extract nested Aadhar address and Bank details."""
    address = "N/A"
    bank = "N/A"
    
    if full_response_json:
        try:
            # The fullResponseJSON is a string in the DB and must be loaded as a JSON object
            data = json.loads(full_response_json)
            
            # --- Extract Address (from Digilocker/Aadhaar Action) ---
            # Finds the first action of type 'digilocker'
            aadhaar_action = next((a for a in data.get('actions', []) if a.get('type') == 'digilocker'), None)
            if aadhaar_action:
                aadhaar_details = aadhaar_action.get('details', {}).get('aadhaar', {})
                current_address = aadhaar_details.get('current_address')
                if current_address:
                    address = current_address
            
            # --- Extract Bank Details (from Penny Drop Action) ---
            # Finds the first action of type 'penny_drop'
            penny_drop_action = next((a for a in data.get('actions', []) if a.get('type') == 'penny_drop'), None)
            if penny_drop_action:
                penny_drop_details = penny_drop_action.get('details', {})
                beneficiary_acc = penny_drop_details.get('beneficiary_account_no', 'N/A')
                ifsc = penny_drop_details.get('ifsc', 'N/A')
                bank_name = penny_drop_details.get('bank_name', 'N/A')
                
                if beneficiary_acc != 'N/A' and ifsc != 'N/A':
                    bank = f"Bank: {bank_name}, A/C: {beneficiary_acc}, IFSC: {ifsc}"
                
        except json.JSONDecodeError:
            print("Error: fullResponseJSON is not valid JSON.")
        except Exception as e:
            # Catches issues like missing keys in the nested structure
            print(f"Error parsing KYC JSON structure: {e}")
            pass
            
    return address, bank



# ------------------ UPDATE USER PROFILE (UNCHANGED) ------------------
@app.post("/api/user-profile/update")
def update_user_profile(profile_data: UserProfileUpdate):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # 1. Check if the user exists
        cursor.execute("SELECT COUNT(*) FROM dbo.ContributorUsers WHERE email = ?", profile_data.email)
        if cursor.fetchone()[0] == 0:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found.")
        
        # 2. Execute the UPDATE statement
        update_query = """
        UPDATE dbo.ContributorUsers
        SET phone = ?, bio = ?, photoUrl = ?
        WHERE email = ?
        """
        # pyodbc automatically maps parameters to placeholders (safe against SQL injection)
        cursor.execute(
            update_query,
            profile_data.phone,
            profile_data.bio,
            profile_data.photoUrl,
            profile_data.email
        )
        
        # 3. Commit the changes to the database
        conn.commit()
        
        return {"message": "Profile updated successfully."}

    except HTTPException as e:
        raise e
        
    except Exception as e:
        # Catch unexpected DB errors
        print(f"❌ Database update error: {e}")
        # Note: In a production environment, avoid showing the internal error detail to the user.
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update profile due to an unexpected server error."
        )
    finally:
        if conn:
            conn.close()


# ------------------ CORRECTED IMAGE UPLOAD ENDPOINT ------------------
@app.post("/api/user-profile/upload-photo")
async def upload_photo(file: UploadFile = File(...)):
    """Accepts an image file, saves it locally using aiofiles, and returns the URL."""
    try:
        file_extension = file.filename.split('.')[-1] if '.' in file.filename else 'png'
        if file_extension.lower() not in ['jpg', 'jpeg', 'png', 'gif']:
             raise HTTPException(status_code=400, detail="Invalid file type.")

        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        
        # 1. Define the full local path (using the IMAGES_DIR defined above)
        file_path = os.path.join(IMAGES_DIR, unique_filename)

        # 2. Use aiofiles.open() for ASYNCHRONOUS file writing
        # This resolves the "_io.BufferedWriter' object does not support the asynchronous context manager protocol" error.
        async with aiofiles.open(file_path, "wb") as buffer:
            # Read the file content in chunks
            while content := await file.read(1024 * 1024): 
                await buffer.write(content) # Use await with aiofiles.write

        # 3. Construct the public URL
        public_photo_url = f"http://localhost:8002/static/images/{unique_filename}"
        
        print(f"✅ Photo saved locally: {file_path}")
        
        return {"message": "File uploaded successfully", "photoUrl": public_photo_url}
        
    except HTTPException as e:
        raise e
    except Exception as e:
        print(f"❌ Photo upload error: {e}")
        # Return a 500 status with the error detail
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to upload photo: {e}"
        )
    
class Contribution(BaseModel):
    name: str
    email: str
    mobile: str
    project: str
    amount: float
    username: str




@app.get("/api/contributions/recent")
async def get_recent_contributions(
    userId: Optional[str] = Query("", description="Filter by UserId (GUID)")
):
    """
    Returns recent successful contributions by matching UserId -> SMEPayOrders.
    """
    if not userId:
        return []

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # ✅ SMEPayOrders (c) से केवल SUCCESS स्टेटस वाले हालिया 10 रिकॉर्ड फ़ेच करना 
        query = """
            SELECT TOP (10) 
                c.Amount,
                CONVERT(DATETIME2, c.CreatedAt) AS CreatedAtFixed, -- ODBC Error (-155) फिक्स के लिए
                p.title AS projectName,
                p.type AS projectType,
                p.profitPlan AS potentialProfit,
                c.Status  -- ✅ नया Status कॉलम जोड़ा गया
            FROM SMEPayOrders AS c
            LEFT JOIN Projects AS p ON c.ProjectID = p.ProjectID 
            WHERE c.UserId = ? AND c.PaymentStatus = 'SUCCESS' -- ✅ SUCCESS स्टेटस की कंडीशन जोड़ी गई
            ORDER BY c.CreatedAt DESC;
        """
        cursor.execute(query, userId)
        rows = cursor.fetchall()
        
        if not rows:
            return []

        # कॉलम नामों को क्रम में परिभाषित करना
        columns = ['amount', 'date', 'projectName', 'projectType', 'potentialProfit', 'status']
        
        results = []
        for row in rows:
            row_dict = dict(zip(columns, row))
            date_val = row_dict.get("date")
            
            date_str = None
            if date_val:
                if isinstance(date_val, (datetime.datetime, datetime.date)):
                    date_str = date_val.strftime("%Y-%m-%d %H:%M:%S")
                else:
                    date_str = str(date_val)

            results.append({
                "projectName": row_dict.get("projectName") or "-",
                "projectType": row_dict.get("projectType") or "-",
                "amount": float(row_dict.get("amount") or 0),
                "date": date_str,
                "status": row_dict.get("status") or "N/A", # ✅ अब डेटाबेस से Status का उपयोग किया जा रहा है
                "potentialProfit": row_dict.get("potentialProfit") if row_dict.get("potentialProfit") else None
            })

        return results

    except Exception as e:
        print(f"❌ Error fetching recent SMEPayOrders for userId {userId}: {e}")
        raise HTTPException(status_code=500, detail="Error fetching recent contributions")
    finally:
        if conn:
            conn.close()


@app.get("/api/contributions/summary")
async def contribution_summary(
    userId: Optional[str] = Query("", description="Filter by UserId (GUID)")
):
    """
    Returns summary stats for the dashboard by matching UserId -> SMEPayOrders (SUCCESS only)
    and includes wallet balance from ContributorUsers table.
    """
    default_summary = {
        "totalContributions": 0,
        "totalAmount": 0.0,
        "uniqueProjects": 0,
        "lastContributionDate": None,
        "projects": [],
        "walletBalance": 0.0
    }
    if not userId:
        return default_summary

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # ✅ Contribution summary for SUCCESS only
        summary_query = """
            SELECT 
                ISNULL(SUM(c.Amount), 0) AS TotalAmount,
                COUNT(DISTINCT c.ProjectID) AS UniqueProjects,
                COUNT(c.OrderID) AS TotalContributionsCount,
                CONVERT(DATETIME2, MAX(c.CreatedAt)) AS LastContributionDate
            FROM SMEPayOrders AS c
            WHERE c.UserId = ? AND c.PaymentStatus = 'SUCCESS';
        """
        cursor.execute(summary_query, userId)
        summary_row = cursor.fetchone()

        # ✅ Per-project contribution details
        project_details_query = """
            SELECT p.title, ISNULL(SUM(c.Amount), 0) as totalAmount
            FROM SMEPayOrders c
            JOIN Projects p ON c.ProjectID = p.ProjectID
            WHERE c.UserId = ? AND c.PaymentStatus = 'SUCCESS'
            GROUP BY p.title
            ORDER BY totalAmount DESC
        """
        cursor.execute(project_details_query, userId)
        proj_rows = cursor.fetchall()

        # ✅ Wallet balance from ContributorUsers
        wallet_query = "SELECT ISNULL(WalletBalance, 0) FROM ContributorUsers WHERE UserId = ?"
        cursor.execute(wallet_query, userId)
        wallet_row = cursor.fetchone()
        wallet_balance = float(wallet_row[0] or 0.0)

        # Process summary
        total_amount = summary_row[0] if summary_row else 0.0
        unique_projects = summary_row[1] if summary_row else 0
        total_count = summary_row[2] if summary_row else 0
        last_contribution_date = summary_row[3] if summary_row else None

        last_contribution_date_str = None
        if last_contribution_date:
            if isinstance(last_contribution_date, (datetime.datetime, datetime.date)):
                last_contribution_date_str = last_contribution_date.strftime("%Y-%m-%d %H:%M:%S")
            else:
                last_contribution_date_str = str(last_contribution_date)

        projects_list = [{"projectName": r[0], "totalAmount": float(r[1] or 0)} for r in proj_rows]

        summary = {
            "totalContributions": int(total_count or 0),
            "totalAmount": float(total_amount or 0),
            "uniqueProjects": int(unique_projects or 0),
            "lastContributionDate": last_contribution_date_str,
            "projects": projects_list,
            "walletBalance": wallet_balance  # ✅ from ContributorUsers
        }
        return summary

    except Exception as e:
        print("❌ Error computing SMEPayOrders summary:", e)
        raise HTTPException(status_code=500, detail="Error computing contribution summary")
    finally:
        if conn:
            conn.close()


# --- Project Model ---
class Project(BaseModel):
    ProjectID: int
    title: Optional[str]
    englishTitle: Optional[str]
    scriptRegistered: Optional[str]
    scriptProof: Optional[str]
    type: Optional[str]
    language: Optional[str]
    genreCategory: Optional[str]
    genres: Optional[str]
    targetAudience: Optional[str]
    stage: Optional[str]
    briefStory: Optional[str]
    aboutProject: Optional[str]
    whySupport: Optional[str]
    timeline: Optional[str]
    fundingGoal: Optional[float]
    minContribution: Optional[float]
    utilization: Optional[str]
    recoveryPlan: Optional[str]
    profitPlan: Optional[float]
    producer: Optional[str]
    team: Optional[str]      # JSON string
    experience: Optional[str]
    marketingPlan: Optional[str]
    supportNeeded: Optional[str]  # JSON string
    videoLink: Optional[str]
    rights: Optional[bool]
    terms: Optional[bool]
    consent: Optional[bool]
    posters: Optional[str]   # JSON string
    CreatedAt: Optional[str]


# --- Fetch Projects API ---
@app.get("/api/projects")
async def get_projects():
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # ✅ Fetch only Approved projects
        query = "SELECT p.*, ISNULL((SELECT SUM(o.Amount) FROM dbo.SMEPayOrders o WHERE o.ProjectID = p.ProjectID AND o.PaymentStatus = 'SUCCESS'), 0) AS AmountRaised FROM dbo.Projects p WHERE p.status = 'Approved' ORDER BY p.CreatedAt DESC"
        cursor.execute(query)
        rows = cursor.fetchall()
        if not rows:
            return []

        columns = [column[0] for column in cursor.description]
        projects = []
        for row in rows:
            project_dict = dict(zip(columns, row))

            # Parse JSON fields safely
            for field in ["team", "supportNeeded", "posters"]:
                if project_dict.get(field):
                    try:
                        project_dict[field] = json.loads(project_dict[field])
                    except Exception:
                        project_dict[field] = []
                else:
                    project_dict[field] = []

            projects.append(project_dict)

        return projects
    finally:
        if conn:
            conn.close()


@app.get("/api/projects/approved")
async def get_approved_projects():
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM dbo.Projects WHERE status = 'Approved' ORDER BY CreatedAt DESC"
        cursor.execute(query)
        rows = cursor.fetchall()
        if not rows:
            return []

        columns = [column[0] for column in cursor.description]
        projects = []
        for row in rows:
            project_dict = dict(zip(columns, row))

            # Parse JSON fields safely
            for field in ["team", "supportNeeded", "posters"]:
                if project_dict.get(field):
                    try:
                        project_dict[field] = json.loads(project_dict[field])
                    except Exception:
                        project_dict[field] = []
                else:
                    project_dict[field] = []

            projects.append(project_dict)

        return projects
    finally:
        if conn:
            conn.close()


from fastapi import APIRouter, HTTPException, status

@app.get("/api/projects/contributed/{user_id}")
async def get_contributed_projects(user_id: str):
    """
    Fetches projects for which the provided user_id has a 'SUCCESS' payment 
    by joining Projects and SMEPayOrders.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # ✅ FINAL CORRECT SQL QUERY: Filters by dynamic UserId AND Status='SUCCESS'
        query = """
        SELECT DISTINCT
            p.* -- Select all project details
        FROM 
            dbo.Projects p
        INNER JOIN 
            dbo.SMEPayOrders o ON p.ProjectID = o.ProjectID
        WHERE 
            o.UserId = ?          -- 💡 Uses the dynamic user_id from the URL
            AND o.PaymentStatus = 'SUCCESS' -- 💡 Filters only successful payments
        ORDER BY 
            p.CreatedAt DESC;
        """
        
        # Execute the query, passing the dynamic user_id
        cursor.execute(query, (user_id,)) 
        rows = cursor.fetchall()
        
        if not rows:
            return []

        columns = [column[0] for column in cursor.description]
        projects = []
        for row in rows:
            project_dict = dict(zip(columns, row))

            # Safely parse JSON fields (as needed for your project data)
            for field in ["team", "supportNeeded", "posters"]:
                if project_dict.get(field):
                    try:
                        project_dict[field] = json.loads(project_dict[field])
                    except Exception:
                        project_dict[field] = []
                else:
                    project_dict[field] = []

            projects.append(project_dict)

        return projects
        
    except Exception as e:
        print(f"Database error while fetching contributions for user {user_id}: {e}")
        # Assuming pyodbc error handling is available

        if isinstance(e, pyodbc.Error):
             raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Database query failed: {e.args[1]}")
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="Could not fetch contributed projects due to a server error."
        )
    finally:
        if conn:
            conn.close()

# @app.get("/api/projects/{project_id}")
# async def get_project_by_id(project_id: int):
#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM dbo.Projects WHERE ProjectID = ?", project_id)
#         row = cursor.fetchone()
#         if not row:
#             raise HTTPException(status_code=404, detail="Project not found")

#         columns = [col[0] for col in cursor.description]
#         project = dict(zip(columns, row))

#         # Parse JSON fields
#         for field in ["team", "supportNeeded", "posters"]:
#             if project.get(field):
#                 try:
#                     project[field] = json.loads(project[field])
#                 except Exception:
#                     project[field] = []
#             else:
#                 project[field] = []

#         # Optional: map gallery & trailerUrl
#         project["gallery"] = project.get("posters", [])
#         project["trailerUrl"] = project.get("videoLink", "")

#         # Optional: Contribution & Status dummy fields for frontend
#         project["contributionDetails"] = project.get("whySupport", "")
#         project["investmentFeatures"] = project.get("supportNeeded", [])
#         project["statusFeatures"] = [
#             {"title": "Stage", "detail": project.get("stage", ""), "icon": "fas fa-film"},
#             {"title": "Profit Plan", "detail": f"{project.get('profitPlan', 0)}%", "icon": "fas fa-chart-line"},
#         ]
#         project["progressPercent"] = 0  # can be calculated if you have funding data
#         project["progressText"] = f"{project.get('status', 'Pending')}"

#         return project
#     finally:
#         if conn:
#             conn.close()


@app.get("/api/projects/{project_id}/{title}")
async def get_project_by_id_and_title(project_id: int, title: str):
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Fetch project by ID and title
        cursor.execute(
            "SELECT * FROM dbo.Projects WHERE ProjectID = ?",
            (project_id)
        )
        row = cursor.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Project not found")

        columns = [col[0] for col in cursor.description]
        project = dict(zip(columns, row))

        # Parse JSON fields
        for field in ["team", "supportNeeded", "posters"]:
            if project.get(field):
                try:
                    project[field] = json.loads(project[field])
                except Exception:
                    project[field] = []
            else:
                project[field] = []

        # Map gallery & trailerUrl
        project["gallery"] = project.get("posters", [])
        project["trailerUrl"] = project.get("videoLink", "")

        # Contribution & Status dummy fields
        project["contributionDetails"] = project.get("whySupport", "")
        project["investmentFeatures"] = project.get("supportNeeded", [])
        project["statusFeatures"] = [
            {"title": "Stage", "detail": project.get("stage", ""), "icon": "fas fa-film"},
            {"title": "Profit Plan", "detail": f"{project.get('profitPlan', 0)}%", "icon": "fas fa-chart-line"},
        ]
        project["progressPercent"] = 0  # can be calculated if funding data exists
        project["progressText"] = f"{project.get('status', 'Pending')}"

        return project
    except Exception as e:
        print(f"[ERROR] Error fetching project: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()
    


@app.get("/api/projects/{project_id}/{user_id}")
async def get_project_by_id(project_id: int, user_id: str):
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # ✅ Fetch full project details safely
        cursor.execute("SELECT * FROM dbo.Projects WHERE ProjectID = ?", (project_id,))
        row = cursor.fetchone()

        if not row:
            raise HTTPException(status_code=404, detail="Project not found")

        columns = [col[0] for col in cursor.description]
        project = dict(zip(columns, row))

        # ✅ Safely parse JSON fields (like posters, team, supportNeeded)
        for field in ["team", "supportNeeded", "posters"]:
            value = project.get(field)
            if isinstance(value, str):
                try:
                    project[field] = json.loads(value)
                except Exception:
                    project[field] = [value] if value else []
            elif value:
                project[field] = value
            else:
                project[field] = []

        # ✅ Fetch user’s total contributed amount
        cursor.execute("""
            SELECT ISNULL(SUM(Amount), 0)
            FROM dbo.SMEPayOrders
            WHERE ProjectID = ? AND UserID = ? AND PaymentStatus = 'SUCCESS'
        """, (project_id, user_id))
        total_amount = cursor.fetchone()[0] or 0
        project["totalAmount"] = float(total_amount)

        # ✅ Calculate total raised (all users)
        cursor.execute("""
            SELECT ISNULL(SUM(Amount), 0)
            FROM dbo.SMEPayOrders
            WHERE ProjectID = ? AND PaymentStatus = 'SUCCESS'
        """, (project_id,))
        total_raised = cursor.fetchone()[0] or 0
        project["totalRaised"] = float(total_raised)

        # ✅ Compute funding progress
        target = project.get("fundingGoal") or 0
        try:
            project["progressPercent"] = round(
                (project["totalRaised"] / target) * 100, 2
            ) if target > 0 else 0
        except Exception:
            project["progressPercent"] = 0

        project["progressText"] = f"{project['progressPercent']}% funded"

        # ✅ Map fields for frontend compatibility
        project["gallery"] = project.get("posters", [])
        project["trailerUrl"] = project.get("videoLink", "")
        project["category"] = project.get("genreCategory", "N/A")
        project["title"] = project.get("title", "Untitled Project")
        project["imageURL"] = (
            project["gallery"][0] if project["gallery"] else None
        )

        return project

    except Exception as e:
        print(f"❌ Error fetching project {project_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Error fetching project details: {e}")

    finally:
        if conn:
            conn.close()

# --- Blog APIs ---
@app.post("/api/submit-blog")
async def submit_blog(blog_post: BlogPost):
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        formatted_schedule_date = None
        if blog_post.scheduleDate:
            dt_obj = datetime.datetime.fromisoformat(blog_post.scheduleDate)
            formatted_schedule_date = dt_obj.strftime('%Y-%m-%d %H:%M:%S')

        columns = [
            "title", "slug", "content", "meta_description", "status",
            "scheduleDate", "featuredImage", "categories", "tags"
        ]
        params = (
            blog_post.title,
            blog_post.slug,
            blog_post.content,
            blog_post.meta_description,
            blog_post.status,
            formatted_schedule_date,
            blog_post.featuredImage,
            json.dumps(blog_post.categories),
            json.dumps(blog_post.tags)
        )
        placeholders = ", ".join("?" for _ in columns)
        insert_query = f"INSERT INTO dbo.BlogPosts ({', '.join(columns)}) VALUES ({placeholders})"

        cursor.execute(insert_query, *params)
        conn.commit()
        return {"message": "✅ Blog post saved successfully!"}
    finally:
        if conn:
            conn.close()

@app.get("/api/get-blogs")
async def get_blogs():
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM dbo.BlogPosts ORDER BY dateCreated DESC"
        cursor.execute(query)
        rows = cursor.fetchall()
        if not rows:
            return []
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in rows]
    finally:
        if conn:
            conn.close()


# Pydantic Model with ProjectID added
class Transaction(BaseModel):
    UserId: Optional[str] = None
    OrderID: str
    Name: str
    Email: str
    Mobile: str
    Amount: float
    CreatedAt: datetime.datetime
    Status: Optional[str] = None
    ProjectTitle: Optional[str] = None
    ProjectID: Optional[str] = None # <-- ProjectID Added Here
    

# from fastapi import APIRouter, HTTPException, Query, status
# from typing import List, Optional
# from fastapi import Query, HTTPException
# import pyodbc


@app.get("/api/transactions/history")
def get_transaction_history(
    user_id: str = Query(..., description="Logged-in user's ID"),
    search_query: Optional[str] = Query(None, description="Search term for Name, Email, OrderID, or Project Title"),
):
    """
    ✅ Fetch transaction history for a specific user.
    Uses PaymentStatus instead of Status.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        sql_query = """
        SELECT
            o.OrderID,
            o.UserId,
            o.Name,
            o.Email,
            o.Mobile,
            o.Amount,
            o.CreatedAt,
            o.PaymentStatus,
            ISNULL(p.title, 'N/A') AS ProjectTitle,
            o.ProjectID
        FROM dbo.SMEPayOrders AS o
        LEFT JOIN dbo.Projects AS p 
            ON TRY_CONVERT(INT, o.ProjectID) = p.ProjectID
        WHERE o.UserId = ?
        """

        params = [user_id]

        if search_query:
            search_pattern = f"%{search_query}%"
            sql_query += """
                AND (
                    o.Name LIKE ? OR 
                    o.Email LIKE ? OR 
                    o.OrderID LIKE ? OR
                    p.title LIKE ?
                )
            """
            params.extend([search_pattern] * 4)

        sql_query += " ORDER BY o.CreatedAt DESC"

        cursor.execute(sql_query, params)
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        transactions = []
        for row in rows:
            tx = dict(zip(columns, row))

            # ✅ Handle None safely
            tx["OrderID"] = tx.get("OrderID") or ""
            tx["UserId"] = tx.get("UserId") or ""
            tx["Name"] = tx.get("Name") or "N/A"
            tx["Email"] = tx.get("Email") or "N/A"
            tx["Mobile"] = tx.get("Mobile") or "N/A"
            tx["PaymentStatus"] = tx.get("PaymentStatus") or "Pending"
            tx["ProjectTitle"] = tx.get("ProjectTitle") or "N/A"
            tx["ProjectID"] = tx.get("ProjectID") or "N/A"
            tx["Amount"] = float(tx.get("Amount") or 0)
            tx["CreatedAt"] = str(tx.get("CreatedAt") or "")

            transactions.append(tx)

        return transactions

    except pyodbc.Error as ex:
        print(f"❌ SQL Error: {ex}")
        raise HTTPException(status_code=500, detail=f"Database query failed: {ex}")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        raise HTTPException(status_code=500, detail=f"Server error: {e}")
    finally:
        if conn:
            conn.close()

# ==========================================================
# 📧 SMTP Email Configuration (cinevestor.in)
# ==========================================================
SMTP_SERVER = "s2969.sgp1.stableserver.net"
SMTP_PORT = 465  # SSL
SMTP_USER = "donotreply@cinevestor.in"
SMTP_PASSWORD = "CineVision@789"


# ==========================================================
# 🔑 Reset Token Storage (temporary, in-memory)
# ==========================================================
RESET_TOKENS = {}


@app.post("/api/forgot-password")
def forgot_password(email: str = Form(...)):
    print("DEBUG: Forgot password request for:", email)

    # ✅ Import datetime only for this function — no global effect
    datetime_module = __import__("datetime")
    datetime = datetime_module.datetime
    timedelta = datetime_module.timedelta

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # 1️⃣ Verify user email exists
        cursor.execute("SELECT userId, username FROM dbo.ContributorUsers WHERE email = ?", email)
        user = cursor.fetchone()
        print("DEBUG: Query result:", user)

        if not user:
            raise HTTPException(status_code=404, detail=f"No user found for '{email}'")

        # 2️⃣ Generate reset token + expiry
        token = secrets.token_urlsafe(32)
        expires_at = datetime.utcnow() + timedelta(minutes=15)
        RESET_TOKENS[token] = {"userId": user[0], "expires": expires_at}

        reset_link = f"http://localhost:3000/reset-password?token={token}"
        print("DEBUG: Reset link:", reset_link)

        # 3️⃣ Build email message
        msg = MIMEMultipart("alternative")
        msg["From"] = SMTP_USER
        msg["To"] = email
        msg["Subject"] = "Password Reset Request - Cinevestor"

        text = f"""Hi {user[1]},
Click the link below to reset your password:
{reset_link}

This link expires in 15 minutes.
— Cinevestor Team"""

        html = f"""
        <html>
            <body style='font-family:Arial,sans-serif;'>
                <h3>Hello {user[1]},</h3>
                <p>Click the button below to reset your password:</p>
                <a href="{reset_link}" 
                   style="background:#ff8906;color:white;padding:10px 15px;text-decoration:none;border-radius:6px;">
                   Reset Password
                </a>
                <p>This link will expire in 15 minutes.</p>
                <br>
                <p>— Cinevestor Team</p>
            </body>
        </html>
        """

        msg.attach(MIMEText(text, "plain"))
        msg.attach(MIMEText(html, "html"))

        # 4️⃣ Send Email via SMTP
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)

        print("✅ Password reset email sent successfully to:", email)
        return {"message": "Password reset link sent successfully!"}

    except Exception as ex:
        print("❌ Error sending email:", ex)
        raise HTTPException(status_code=500, detail=f"Error sending reset email: {str(ex)}")

    finally:
        conn.close()

from fastapi import HTTPException


class ResetPasswordRequest(BaseModel):
    token: str
    password: str


@app.post("/api/reset-password")
def reset_password(req: ResetPasswordRequest):
    # ✅ Import datetime safely (avoid global conflict)
    datetime_module = __import__("datetime")
    datetime = datetime_module.datetime

    token_data = RESET_TOKENS.get(req.token)

    if not token_data:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    # ✅ Use local datetime reference
    if token_data["expires"] < datetime.utcnow():
        del RESET_TOKENS[req.token]
        raise HTTPException(status_code=400, detail="Token expired")

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "UPDATE dbo.ContributorUsers SET password = ? WHERE userId = ?",
            req.password,
            token_data["userId"],
        )
        conn.commit()
        del RESET_TOKENS[req.token]
        print(f"✅ Password reset successful for user ID: {token_data['userId']}")
        return {"message": "Password reset successful!"}

    except Exception as ex:
        print("❌ Database error:", ex)
        raise HTTPException(status_code=500, detail="Failed to update password")

    finally:
        conn.close()

# --- Root ---
@app.get("/health-check")
def health_check():
    return {
        "status": "🟢 OK",
        "service": "🎬 CineVestor Website Backend",
        "message": "✨ CineVestor Website service is up and running smoothly!",
        "details": {
            "uptime": "Service is healthy and operational"
        }
    }


# --- Entry Point ---
if __name__ == "__main__":
    threading.Thread(target=auto_refresh_firewall, daemon=True).start()
    uvicorn.run(app, host="0.0.0.0", port=8000)






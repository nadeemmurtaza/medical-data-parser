import json
import hashlib

# Mock Medical Record (JSON format)
patient_data = {
    "patient_id": "12345",
    "name": "John Doe",
    "condition": "Type 2 Diabetes",
    "medication": "Metformin",
    "visit_date": "2024-10-12"
}

def anonymize_data(record):
    """
    Hides Patient Name and IDs for HIPAA Compliance
    before sending data to AI models or Analytics.
    """
    # Create a secure hash of the ID
    secure_id = hashlib.sha256(record["patient_id"].encode()).hexdigest()
    
    # Create a new safe record
    safe_record = {
        "hash_id": secure_id[:12], # Only show first 12 chars
        "condition": record["condition"],
        "medication": record["medication"],
        "status": "ANONYMIZED"
    }
    
    return safe_record

# Run the function
if __name__ == "__main__":
    print("Original Data:", patient_data)
    print("HIPAA Safe Data:", anonymize_data(patient_data))
  

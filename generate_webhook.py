import requests

url = "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON"

payload = {
    "name": "Devansh Khandelwal",
    "regNo": "22BCE287",
    "email": "devansh@gmail.com"
}

response = requests.post(url, json=payload)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())

webhook_url = response.json()["webhook"]
access_token = response.json()["accessToken"]

final_query = """
SELECT 
    p.AMOUNT AS SALARY,
    CONCAT(e.FIRST_NAME, ' ', e.LAST_NAME) AS NAME,
    TIMESTAMPDIFF(YEAR, e.DOB, CURDATE()) AS AGE,
    d.DEPARTMENT_NAME
FROM PAYMENTS p
JOIN EMPLOYEE e 
    ON p.EMP_ID = e.EMP_ID
JOIN DEPARTMENT d 
    ON e.DEPARTMENT = d.DEPARTMENT_ID
WHERE DAY(p.PAYMENT_TIME) != 1
ORDER BY p.AMOUNT DESC
LIMIT 1;
"""

headers = {
    "Authorization": access_token,
    "Content-Type": "application/json"
}

submission_payload = {
    "finalQuery": final_query
}

submit_response = requests.post(
    webhook_url,
    json=submission_payload,
    headers=headers
)

print("Submission Status:", submit_response.status_code)
print("Submission Response:", submit_response.text)

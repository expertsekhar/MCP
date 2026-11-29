
import requests

def get_customer(customer_id):
    r = requests.post("http://localhost:3000/tools/getCustomerInfo",
                      json={"customerId":customer_id})
    return r.json()

if __name__ == "__main__":
    print(get_customer("C1001"))

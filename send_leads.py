import os
import requests

# Use environment variables for tokens (DON'T put real tokens here)
HUBSPOT_TOKEN = os.getenv('HUBSPOT_TOKEN')
MATCHTRADE_TOKEN = os.getenv('MATCHTRADE_TOKEN')
MATCHTRADE_OFFER_UUID = '926cc320-5c96-4a57-a71c-9fce01fa77e6'

HUBSPOT_CONTACTS_URL = 'https://api.hubapi.com/crm/v3/objects/contacts'

headers_hubspot = {
    'Authorization': f'Bearer {HUBSPOT_TOKEN}'
}

headers_matchtrade = {
    'Authorization': f'Bearer {MATCHTRADE_TOKEN}',
    'Content-Type': 'application/json'
}

def get_hubspot_contacts():
    params = {
        'limit': 10,
        'properties': 'firstname,lastname,email,phone,country'
    }
    response = requests.get(HUBSPOT_CONTACTS_URL, headers=headers_hubspot, params=params)
    if response.status_code == 200:
        return response.json().get('results', [])
    else:
        print('Failed to fetch contacts from HubSpot:', response.text)
        return []

def send_to_matchtrade(contact):
    data = {
        "email": contact.get('properties', {}).get('email', ''),
        "offerUuid": MATCHTRADE_OFFER_UUID,
        "personalDetails": {
            "firstname": contact.get('properties', {}).get('firstname', ''),
            "lastname": contact.get('properties', {}).get('lastname', '')
        },
        "contactDetails": {
            "phoneNumber": contact.get('properties', {}).get('phone', '')
        },
        "addressDetails": {
            "country": contact.get('properties', {}).get('country', '')
        }
    }
    response = requests.post('https://broker-api-wl.match-trade.com/v1/accounts', headers=headers_matchtrade, json=data)
    if response.status_code in (200, 201):
        print(f"Sent lead {data['email']} to MatchTrade")
        return True
    else:
        print(f"Failed to send lead {data['email']}:", response.text)
        return False

def main():
    contacts = get_hubspot_contacts()
    for contact in contacts:
        send_to_matchtrade(contact)

if __name__ == "__main__":
    main()

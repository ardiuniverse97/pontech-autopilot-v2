import modules.config as config
import requests

# UPDATE SHIP PENDING
def update_ship_pending(content):
  requests.post(
    url=config.ship_pending_url,
    headers={'Content-Type': 'application/json'},
    json=content
  ) 

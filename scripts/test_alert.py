import os
from dotenv import load_dotenv

load_dotenv()

import utils

print("Testing Africa's Talking API...")
utils.send_alert('+254711123456', 'Macbook Tracker Test')

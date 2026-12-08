"""
title: New Signup
author: Billy Carlyle
Send emails via mail when a new user signs up to the platform.
"""

import subprocess
from typing import Dict, Any

class Event:
    def __init__(self):
        pass

    async def event(
        self,
        event: dict,
        __event_id__: str = None,
        __event_name__: str = None,
        __id__: str = None,
        __app__=None,
        __request__=None,
    ):
        if __event_name__ == "auth.signup":
            actor = event.get("actor", {})
            user_name = actor.get("name", "Unknown")
            user_email = actor.get("email", "No email provided")

            subject = f"Open-WebUI new user signup: {user_name}"
            body = f"A new user, {user_name}, has signed up to Open-WebUI with the email address: {user_email}."

            admin_email = "admin@exampleinstitution.ac.uk"

            try:
                process = subprocess.Popen(
                    ["mail", "-s", subject, admin_email],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                )
                stdout, stderr = process.communicate(input=body)

                if process.returncode != 0:
                    print(f"mail command failed: {stderr}")
            except Exception as e:
                print(f"Error executing mail command: {str(e)}")


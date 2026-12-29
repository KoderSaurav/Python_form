
from fastapi import FastAPI, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import Contact
from schemas import ContactCreate, ContactResponse

app = FastAPI(title="Contact Form Application")

Base.metadata.create_all(bind=engine)




@app.get("/", response_class=HTMLResponse)
def contact_form():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Contact Form</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f2f4f7;
                padding: 40px;
            }

            .container {
                max-width: 450px;
                margin: auto;
                background: white;
                padding: 25px;
                border-radius: 10px;
            }

            input, textarea {
                width: 100%;
                padding: 12px;
                margin: 10px 0;
                box-sizing: border-box;
            }

            button {
                width: 100%;
                padding: 12px;
                background: #2563eb;
                color: white;
                border: none;
                cursor: pointer;
            }

            #result {
                margin-top: 15px;
                color: green;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h2>Contact Us</h2>

            <form id="contactForm">
                <input
                    type="text"
                    id="name"
                    placeholder="Enter your name"
                    required
                >

                <input
                    type="email"
                    id="email"
                    placeholder="Enter your email"
                    required
                >

                <textarea
                    id="message"
                    placeholder="Enter your message"
                    rows="5"
                    required
                ></textarea>

                <button type="submit">Submit</button>
            </form>

            <p id="result"></p>
        </div>

        <script>
            document.getElementById("contactForm")
                .addEventListener("submit", async function(event) {

                event.preventDefault();

                const contact = {
                    name: document.getElementById("name").value,
                    email: document.getElementById("email").value,
                    message: document.getElementById("message").value
                };

                const result = document.getElementById("result");

                try {
                    const response = await fetch("/api/contacts", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify(contact)
                    });

                    const data = await response.json();

                    if (response.ok) {
                        result.textContent = "Contact submitted successfully!";
                        document.getElementById("contactForm").reset();
                    } else {
                        result.textContent = data.detail
                            ? JSON.stringify(data.detail)
                            : "Submission failed.";
                    }
                } catch (error) {
                    result.textContent = "Unable to connect to server.";
                }
            });
        </script>
    </body>
    </html>
    """

@app.post("/api/contacts", response_model=ContactResponse, status_code=201)
def create_contact(
    contact: ContactCreate,
    db: Session = Depends(get_db)
):
    new_contact = Contact(
        name=contact.name,
        email=contact.email,
        message=contact.message
    )

    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)

    return new_contact

@app.get("/api/contacts", response_model=list[ContactResponse])
def get_contacts(db: Session = Depends(get_db)):
    return db.query(Contact).all()


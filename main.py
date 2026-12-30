
import cloudinary.uploader

from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from psycopg2.extras import RealDictCursor

from database import get_connection, create_table
from cloudinary_config import cloudinary
from schemas import MobileUpdate


app = FastAPI(title="Mobile Phone Management System")


# Create database table
@app.on_event("startup")
def startup():

    create_table()


# Home
@app.get("/")
def home():

    return {
        "message": "WELCOME TO MOBILE PHONE MANAGEMENT SYSTEM"
    }


# Add Mobile
@app.post("/mobiles")
def add_mobile(
    brand: str = Form(...),
    model: str = Form(...),
    price: float = Form(...),
    ram: str = Form(...),
    storage: str = Form(...),
    battery: str = Form(...),
    image: UploadFile = File(None)
):

    image_url = None
    public_id = None

    if price < 0:
        raise HTTPException(
            status_code=400,
            detail="Price cannot be negative"
        )

    if image:

        if not image.content_type or not image.content_type.startswith("image/"):
            raise HTTPException(
                status_code=400,
                detail="Please upload an image file"
            )

        try:
            result = cloudinary.uploader.upload(
                image.file,
                folder="mobile_phones"
            )

            image_url = result["secure_url"]
            public_id = result["public_id"]

        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Image upload failed: {str(e)}"
            )

    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    try:

        cursor.execute("""
            INSERT INTO mobiles
            (brand, model, price, ram, storage, battery,
             image_url, public_id)

            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)

            RETURNING *
        """, (
            brand,
            model,
            price,
            ram,
            storage,
            battery,
            image_url,
            public_id
        ))

        mobile = cursor.fetchone()
        connection.commit()

        return {
            "message": "Mobile added successfully",
            "mobile": dict(mobile)
        }

    except Exception as e:

        connection.rollback()

        if public_id:
            cloudinary.uploader.destroy(public_id)

        raise HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        connection.close()


# View All Mobiles
@app.get("/mobiles")
def get_mobiles():

    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    try:

        cursor.execute("SELECT * FROM mobiles ORDER BY id")

        mobiles = cursor.fetchall()

        return {
            "mobiles": [dict(mobile) for mobile in mobiles]
        }

    finally:
        cursor.close()
        connection.close()


# Get Mobile By ID
@app.get("/mobiles/{mobile_id}")
def get_mobile(mobile_id: int):

    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    try:

        cursor.execute(
            "SELECT * FROM mobiles WHERE id = %s",
            (mobile_id,)
        )

        mobile = cursor.fetchone()

        if not mobile:
            raise HTTPException(
                status_code=404,
                detail="Mobile not found"
            )

        return dict(mobile)

    finally:
        cursor.close()
        connection.close()


# PUT - Update Complete Mobile Details
@app.put("/mobiles/{mobile_id}")
def update_mobile(
    mobile_id: int,
    brand: str = Form(...),
    model: str = Form(...),
    price: float = Form(...),
    ram: str = Form(...),
    storage: str = Form(...),
    battery: str = Form(...),
    image: UploadFile = File(None)
):

    if price < 0:
        raise HTTPException(
            status_code=400,
            detail="Price cannot be negative"
        )

    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    new_public_id = None

    try:

        cursor.execute(
            "SELECT * FROM mobiles WHERE id = %s",
            (mobile_id,)
        )

        old_mobile = cursor.fetchone()

        if not old_mobile:
            raise HTTPException(
                status_code=404,
                detail="Mobile not found"
            )

        image_url = old_mobile["image_url"]
        public_id = old_mobile["public_id"]

        if image:

            if not image.content_type or not image.content_type.startswith("image/"):
                raise HTTPException(
                    status_code=400,
                    detail="Please upload an image file"
                )

            result = cloudinary.uploader.upload(
                image.file,
                folder="mobile_phones"
            )

            image_url = result["secure_url"]
            new_public_id = result["public_id"]

        cursor.execute("""
            UPDATE mobiles
            SET brand = %s,
                model = %s,
                price = %s,
                ram = %s,
                storage = %s,
                battery = %s,
                image_url = %s,
                public_id = %s

            WHERE id = %s

            RETURNING *
        """, (
            brand,
            model,
            price,
            ram,
            storage,
            battery,
            image_url,
            new_public_id if image else public_id,
            mobile_id
        ))

        updated_mobile = cursor.fetchone()

        connection.commit()

        if image and public_id:
            try:
                cloudinary.uploader.destroy(public_id)
            except Exception:
                pass

        return {
            "message": "Mobile updated successfully",
            "mobile": dict(updated_mobile)
        }

    except HTTPException:
        connection.rollback()

        if new_public_id:
            cloudinary.uploader.destroy(new_public_id)

        raise

    except Exception as e:
        connection.rollback()

        if new_public_id:
            cloudinary.uploader.destroy(new_public_id)

        raise HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        connection.close()


# PATCH - Update Selected Mobile Details
@app.patch("/mobiles/{mobile_id}")
def patch_mobile(mobile_id: int, mobile: MobileUpdate):

    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    try:

        cursor.execute(
            "SELECT * FROM mobiles WHERE id = %s",
            (mobile_id,)
        )

        existing_mobile = cursor.fetchone()

        if not existing_mobile:
            raise HTTPException(
                status_code=404,
                detail="Mobile not found"
            )

        update_data = mobile.model_dump(exclude_unset=True)

        if not update_data:
            raise HTTPException(
                status_code=400,
                detail="No fields provided for update"
            )

        if "price" in update_data and update_data["price"] < 0:
            raise HTTPException(
                status_code=400,
                detail="Price cannot be negative"
            )

        allowed_fields = {
            "brand",
            "model",
            "price",
            "ram",
            "storage",
            "battery"
        }

        if not set(update_data).issubset(allowed_fields):
            raise HTTPException(
                status_code=400,
                detail="Invalid fields"
            )

        set_query = ", ".join(
            f"{field} = %s" for field in update_data
        )

        values = list(update_data.values())
        values.append(mobile_id)

        cursor.execute(
            f"""
            UPDATE mobiles
            SET {set_query}
            WHERE id = %s
            RETURNING *
            """,
            values
        )

        updated_mobile = cursor.fetchone()

        connection.commit()

        return {
            "message": "Mobile updated successfully",
            "mobile": dict(updated_mobile)
        }

    except HTTPException:
        connection.rollback()
        raise

    except Exception as e:
        connection.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        connection.close()


# DELETE - Delete Mobile
@app.delete("/mobiles/{mobile_id}")
def delete_mobile(mobile_id: int):

    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    try:

        cursor.execute(
            "SELECT * FROM mobiles WHERE id = %s",
            (mobile_id,)
        )

        mobile = cursor.fetchone()

        if not mobile:
            raise HTTPException(
                status_code=404,
                detail="Mobile not found"
            )

        cursor.execute(
            "DELETE FROM mobiles WHERE id = %s",
            (mobile_id,)
        )

        connection.commit()

        if mobile["public_id"]:
            try:
                cloudinary.uploader.destroy(mobile["public_id"])
            except Exception:
                pass

        return {
            "message": "Mobile deleted successfully"
        }

    finally:
        cursor.close()
        connection.close()


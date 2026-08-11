import sqlite3
import hashlib
import datetime
import MySQLdb
from flask import session
from datetime import datetime
from model import *  
import numpy as np 
import numpy as np
import os 
import datetime

 
 
 

def db_connect():
    _conn = MySQLdb.connect(host="localhost", user="root",
                            passwd="Mahiya3747@", db="vitamin")
    c = _conn.cursor()

    return c, _conn

# -------------------------------register-----------------------------------------------------------------
def user_reg(id,username, password, email, mobile, address,):
    try:
        c, conn = db_connect()
        print(id,username, password, email,
               mobile, address)
        j = c.execute("insert into register (id,username,password,email,mobile,address) values ('"+id+"','"+username +
                      "','"+password+"','"+email+"','"+mobile+"','"+address+"')")
        conn.commit()
        conn.close()
        print(j)
        return j
    except Exception as e:
        print(e)
        return(str(e))


def vit_act(username, vita, vitb, vitc, vitd,vite,vitk):
    vita = float(vita)
    vitb = float(vitb)
    vitc = float(vitc)
    vitd = float(vitd)
    vite = float(vite)
    vitk = float(vitk)
    
        #c, conn = db_connect()
    va=vit_A(vita)
    vb=vit_B(vitb)
    vc=vit_C(vitc)
    vd=vit_D(vitd)
    ve=vit_E(vite)
    vk=vit_K(vitk)
    rec,recdi=reco(va,vb,vc,vd,ve,vk)
    print(username, va, vb, vc, vd,ve,vk,rec,recdi)
    results =[va, vb, vc, vd,ve,vk,rec,recdi]      
        #j = c.execute("insert into upload (username, vita, vitb, vitc, vitd,vite,vitek) values ('"+username+"','"+str(va)+
        #              "','"+str(vb)+"','"+str(vc)+"','"+str(vd)+"','"+str(ve)+"','"+str(vk)+"')")
        #conn.commit()
        #conn.close()
        #print(j)
        #return j
    #except Exception as e:
        #print(e)
    return(results)
        #return(str(e))
# -------------------------------------Login --------------------------------------
def user_loginact(username, password):
    try:
        c, conn = db_connect()
        j = c.execute("select * from register where username='" +
                      username+"' and password='"+password+"'")
        data = c.fetchall()
        for a in data:
           session['uname'] = a[0]
       
        c.fetchall()
        conn.close()
        return j
    except Exception as e:
        return(str(e))
#-------------------------------------Upload Image------------------------------------------
# def user_upload(id,name, image):
#     try:
#         c, conn = db_connect()
#         print(name,image)
#         username = session['username']
#         j = c.execute("insert into upload (id,name,image,username) values ('"+id+"','"+name+"','"+image +"','"+username +"')")
#         conn.commit()
#         conn.close()
#         print(j)
#         return j
#     except Exception as e:
#         print(e)
#         return(str(e))

#---------------------------------------View Images---------------------------------------
def user_viewimages(username):
    c, conn = db_connect()
    c.execute("select * from upload where  username='"+username +"'")
    result = c.fetchall()
    conn.close()
    print("result")
    return result


def vit_info(username,vita,vitb,vitc,vitd,vite):
    c, conn = db_connect()
    c.execute("select * from food ")
    result = c.fetchall()
    conn.close()
    print("result")
    return result


def view_vit(username):
    c, conn = db_connect()
    c.execute("select * from upload where  username='"+username +"'")
    result = c.fetchall()
    conn.close()
    print("result")
    return result

#------------------------------------Track----------------------------------------------------
def v_image(name):
    c, conn = db_connect()
    c.execute("Select * From images where name='"+name+"'")
    result = c.fetchall()
    conn.close()
    print("result")
    return result
# ----------------------------------------------Update Items------------------------------------------
def get_recomendations(name):
    c, conn = db_connect()
    c.execute("Select recomend From recomend where predicted='"+str(name)+"'")
    result = c.fetchall()
    conn.close()
    print("result")
    return result[0]

def get_disease_recommendations(name):
    c, conn = db_connect()
    
    # Get disease name from predicted ID
    c.execute("SELECT diseaserecomend FROM disease WHERE predicted = %s", (str(name),))
    disease_result = c.fetchone()
    
    # Close the connection after fetching disease
    conn.close()
    
    if disease_result:
        # Clean and normalize the fetched disease name
        disease_name = disease_result[0].strip().lower()
        
        # Predefined dictionary with disease-to-medicine mapping (keys normalized to lowercase)
        medicine_recommendations = {
            "xerophthalmia": "Vitamin A supplements",
            "anemia": "Iron supplements, Vitamin B12, Folate",
            "bruising, gum and dental problems, dry hair and skin, and anemia": "Vitamin C supplements",
            "osteomalacia": "Calcium and Vitamin D supplements",
            "crohns disease": "Anti-inflammatory drugs, corticosteroids",
            "cystic fibrosis": "Enzyme supplements, antibiotics",
            "diabetes": "Insulin, Metformin",
            "chronic kidney disease": "ACE inhibitors, Phosphate binders",
            "fungal infection": "Antifungal medications",
            "allergy": "Antihistamines",
            "gerd": "Proton pump inhibitors (PPIs), Antacids",
            "chronic cholestasis": "Ursodeoxycholic acid",
            "drug reaction": "Antihistamines, Corticosteroids",
            "peptic ulcer disease": "Proton pump inhibitors, antibiotics",
            "aids": "Antiretroviral Therapy (ART)",
            "gastroenteritis": "Oral rehydration solutions, antibiotics (if bacterial)",
            "bronchial asthma": "Bronchodilators, Inhaled corticosteroids",
            "hypertension": "ACE inhibitors, Beta-blockers",
            "migraine": "Triptans, Pain relievers",
            "cervical spondylosis": "Pain relievers, Physical therapy",
            "paralysis (brain hemorrhage)": "Anti-coagulants, Physiotherapy",
            "jaundice": "Supportive care, Antiviral medications (if viral hepatitis)",
            "malaria": "Antimalarial drugs",
            "chicken pox": "Antiviral drugs, Pain relievers",
            "dengue": "Fluid replacement, Pain relievers",
            "typhoid": "Antibiotics",
            "hepatitis a": "Supportive treatment, Vaccination",
            "hepatitis b": "Antiviral therapy, Interferon",
            "hepatitis c": "Direct-acting antivirals",
            "hepatitis d": "Interferon alfa",
            "hepatitis e": "Supportive therapy",
            "alcoholic hepatitis": "Corticosteroids, Abstinence",
            "tuberculosis": "Isoniazid, Rifampin",
            "common cold": "Decongestants, Pain relievers",
            "pneumonia": "Antibiotics, Antivirals",
            "dimorphic hemorrhoids(piles)": "Topical creams, High-fiber diet",
            "heart attack": "Aspirin, Nitroglycerin",
            "varicose veins": "Compression stockings, Sclerotherapy",
            "hypothyroidism": "Levothyroxine",
            "hyperthyroidism": "Antithyroid drugs, Beta-blockers",
            "hypoglycemia": "Glucose tablets, Glucagon",
            "osteoarthritis": "Pain relievers, Physical therapy",
            "arthritis": "Anti-inflammatory drugs, Corticosteroids",
            "acne": "Topical retinoids, Antibiotics",
            "urinary tract infection": "Antibiotics",
            "psoriasis": "Topical corticosteroids, Immunosuppressants",
            "impetigo": "Antibiotics, Antibacterial creams"
        }
        
        # Check if normalized disease name exists in the dictionary
        if disease_name in medicine_recommendations:
            medicine_name = medicine_recommendations[disease_name]
        else:
            medicine_name = "No medicine recommendation found"
        
        print("Predicted Disease:", disease_name)
        print("Recommended Medicine:", medicine_name)
        
        # Return disease and medicine
        return {"disease": disease_name.capitalize(), "medicine": medicine_name}
    
    else:
        return {"error": "No disease found for the given ID"}


if __name__ == "__main__":
    print(db_connect())

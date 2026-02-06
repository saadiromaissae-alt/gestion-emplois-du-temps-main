# -*- coding: utf-8 -*-

## auth :logout, vérification de mot de passe, rôle de l’utilisateur.
import bcrypt  #sécuriser et vérifier les mots de passe.
from database import getConnection #lire et ecrire dans la base
from models.user import User #permet de créer, lire ou manipuler un utilisateur dans le programme


def login(username, password):
    """
    Authentifie un utilisateur avec son nom d'utilisateur et mot de passe.
    
    Args:
        username (str): Nom d'utilisateur
        password (str): Mot de passe en clair
        
    Returns:
        User or None: Objet User si authentification réussie, None sinon
    """
    conn = getConnection() #connexion à la base de données
    cursor = conn.cursor() #pour exécuter des requêtes SQL sur la base de données.

    cursor.execute( #exécute une requête SQL
        "SELECT id, username, password, role, full_name FROM users WHERE username = ?",
        (username,) #envoie le nom d’utilisateur à la requête SQL
    )

    row = cursor.fetchone() #cette ligne récupère une seule ligne du résultat de la requête
    conn.close() #ferme la connexion à la base de données.

    if not row:
        return None  # Utilisateur non trouvé

#Si le mot de passe tapé ne correspond pas au mot de passe enregistré
    if not bcrypt.checkpw(password.encode("utf-8"), row["password"]): #bcrypt.checkpw : compare les deux
        return None  # Mot de passe incorrect

    # Création de l'objet User
    user = User(
        id=row["id"],
        username=row["username"],
        role=row["role"],
        full_name=row["full_name"]
    )

    return user

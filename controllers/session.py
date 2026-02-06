#session.py sert à savoir qui est connecté et à gérer la connexion/déconnexion.


current_user = None

def login_user(user):

    global current_user
    current_user = user


def logout_user():
   
    global current_user
    current_user = None


def get_current_user():
   return current_user #Returns: User or None: L'utilisateur connecté ou None
    
   
def is_logged_in():
   #Vérifie si un utilisateur est connecté.
    #Returns: True si connecté, False sinon
    return current_user is not None

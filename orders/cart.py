
CART_SESSION_ID= 'session_cart'

class cart:
    def __init__(self , request):
        self.session= request.session
        cart= self.session.get(CART_SESSION_ID, None)
        if not cart:
            cart= self.session[CART_SESSION_ID]= {}
        self.cart= cart
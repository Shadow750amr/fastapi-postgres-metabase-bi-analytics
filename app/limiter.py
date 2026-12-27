from slowapi import Limiter                                # limiter instancia el limiter
from slowapi.util import get_remote_address                # get remote addres es el objeto que extrae la ip de memoria



# instanciamos el rate limiter con la funcion que leera el ip actual de la sesion
# esta la importamos a main par ahacerlo global y a cada enpoint en routers para aplicar una configuracion especifica con @limiter.limit("5/minute")


limiter = Limiter(key_func=get_remote_address
                    ,default_limits=["100/minute"]
                        ,storage_uri="redis://redis:6379/1") # 1 refiere a la db 1 en redis 0 la usamos para background tasks






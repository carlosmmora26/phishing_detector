import re

class DetectorUrls:
    def __init__(self):
        self.herramientas = {
            'palabras_alerta':["login", "verify", 'update', 'security',
                               'banking', 'paypal', 'urgent', 'immediately'
                               ],
            'simbolos_sosprechosos':['!','@','#','$','%','&','*']
        }
    def investigar_longitud(self, url):
        #This function analizes how long a URL is, usually if theyre
        #too big that would mean that theres something wrong.
        print(f'The URL is this many characters: {len(url)}')
        if len(url) > 75:
            print("The URL has too many characters, this could be phishing")
            return 2
        elif len(url) > 50:
            print("The size URL is bigger than usual be careful ")
            return 1
        else:
            print("The size of the url is regular")
            return 0
    def investigar_palabras(self, url):
        #this function analyzes the words in the url, i add somee keywords
        #if the keywords are found in the url then prints and alert
        print("Looking for keywords")
        puntaje = 0
        url_lower = url.lower()
        for palabra in self.herramientas['palabras_alerta']:
            if palabra in url_lower:
                print(f"I found the word {palabra}")
                puntaje += 1
        if puntaje == 0:
            print("There were no suspicious words found")
        else:
            print(f"I found {puntaje} suspicious words")
        return puntaje

    def investigar_simbolos(self, url):
        #Este metodo busca simbolos poco comunes en URLs
        print("Investigando simbolos!")
        patron = r'[!@#$%^&*()_+=|<>?{}~]'
        simbolos_encontrados = re.findall(patron, url)

        cantidad_simbolos = len(simbolos_encontrados)
        if cantidad_simbolos > 3:
            print("There are a lot of suspicious symbols", f"Los simbolos son {simbolos_encontrados}")
            return 2
        elif cantidad_simbolos > 1:
            print(f"Found symbols {simbolos_encontrados} ")
            return 1
        else:
            print("Thres no suspicous symbols!")
            return 0
    def usa_hhtps(self, url):
        print("Verificando si utiliza HTTPS")
        if url.startswith('https://'):
            print(f"The Url {url}, does use https")
            return 0
        else:
            print("The url does not use http, its not safe ")
            return 2

    def compilacion(self, url):
        print("=" * 60)
        print(f"The url we are looking at is {url}")
        print("=" * 60)

        puntaje_longitud = self.investigar_longitud(url)
        puntaje_palabras = self.investigar_palabras(url)
        puntaje_simbolos = self.investigar_simbolos(url)
        puntaje_https = self.usa_hhtps(url)
        suma_total = puntaje_longitud + puntaje_palabras + puntaje_simbolos + puntaje_https

        print(f"Theres {suma_total} points Overall")

        if suma_total >= 5:
            print("Theres a high risk of phishing")
        elif suma_total >= 3:
            print("Theres medium risk on this site take your precautions")
        else:
            print("Theres low risk, looks secure")

analiza = DetectorUrls()
print("Phishing analizer 1.0")
print("Type stop to stop the program")
while True:
    url_usuario = input("Type the url to analyze")
    if url_usuario.lower() == 'stop':
        print("Goodbye")
        break
    print()
    analiza.compilacion(url_usuario)
    print("\n" + '=' * 60)
    print()
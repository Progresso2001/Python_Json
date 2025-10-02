import json


informacao= """{
    "Pessoa":[
        {
            "nome":"joaquim", 
            "idade":"34",
            "profissão":"programador",
            "linguas_faladas":["Portugues", "inglesd", "russo"]
        },

        {
            "Skills":[
                {
                    "habilidades":["Python", "SQL", "Matemática"],
                    "desporto_preferido":"futebol",
                    "equipa":"Real Madrid"
                }
            ]
        },

        {
            "Sonho":[
                {
                "sonha_para_realizar":"viajar pelo mundo",
                "tipo_carro":["lamborghini", "ferrari", "Nvidia"],
                "tefone":"iphone"
                }

            ]

        }
    ]
}"""
minha_informacao=json.loads(informacao)#alerar de json para python
print(type(minha_informacao))
print(minha_informacao)



#converter de Python a json
import json

dict_informacao= """{
    "Pessoa":[
        {
            "nome":"joaquim", 
            "idade":"34",
            "profissão":"programador",
            "linguas_faladas":["Portugues", "inglesd", "russo"]
        },

        {
            "Skills":[
                {
                    "habilidades":["Python", "SQL", "Matemática"],
                    "desporto_preferido":"futebol",
                    "equipa":"Real Madrid"
                }
            ]
        },

        {
            "Sonho":[
                {
                "sonha_para_realizar":"viajar pelo mundo",
                "tipo_carro":["lamborghini", "ferrari", "Nvidia"],
                "tefone":"iphone"
                }

            ]

        }
    ]
}"""
meu_dict=json.dumps(dict_informacao)#alerar de json para python
print(type(meu_dict))
print(meu_dict)


"""criar um arquivo json"""

import json

informacao_json= {
    "Pessoa":[
        {
            "nome":"joaquim", 
            "idade":"34",
            "profissão":"programador",
            "linguas_faladas":["Portugues", "inglesd", "russo"]
        },

        {
            "Skills":[
                {
                    "habilidades":["Python", "SQL", "Matemática"],
                    "desporto_preferido":"futebol",
                    "equipa":"Real Madrid"
                }
            ]
        },

        {
            "Sonho":[
                {
                "sonho_para_realizar":"viajar pelo mundo",
                "tipo_carro":["lamborghini", "ferrari", "BMW", "Ford"],
                
                }

            ]

        }
    ]
}

with open(r"C:\Users\lenovo\OneDrive\Documents\arquivo_joaquim.json", "w", encoding="utf-8") as arquivo:
    json.dump(informacao_json, arquivo, ensure_ascii=False, indent=2)









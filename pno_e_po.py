class GerarRelatorio:
    
    def gerar(self, titulo=None, *args, rodape=None, **kwargs):   
        
        relatorio = ""
        
        if titulo:
            relatorio += f"# {titulo}\n\n"
            
        for paragrafo in args:
            relatorio += f"{paragrafo}\n"        
            
        if kwargs:
            relatorio += f"{paragrafo}\n"
            for chave, valor in kwargs.items():
                relatorio += f"- **{chave.capitalize()}:** {valor}\n"

        relatorio += f"\n---\n* {rodape} *"
        
        return relatorio

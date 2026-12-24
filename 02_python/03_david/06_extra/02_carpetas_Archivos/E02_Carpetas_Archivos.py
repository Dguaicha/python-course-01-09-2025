import os

if __name__ == "__main__":
    
    BASE_PATH = r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\06_extra\02_carpetas_Archivos\raiz'

    # Ensure BASE_PATH exists
    os.makedirs(BASE_PATH, exist_ok=True)
    os.chdir(BASE_PATH)

    niveles1 = ['01_general', '02_python', '03_javascript']
    niveles2 = ['03_david', '02_estudiante1', '03_estudiante2', '04_estudiante3']
    niveles3 = ['01_basico', '02_intermedio', '03_avanzado']

    for nivel_a in niveles1:

        os.makedirs(nivel_a)
        os.chdir(nivel_a)

        for nivel_b in niveles2:
            os.makedirs(nivel_b)
            os.chdir(nivel_b)

            for nivel_c in niveles3:
                os.makedirs(nivel_c)
                os.chdir(nivel_c)

                with open('temporal.txt','w') as filex:
                    pass

                os.chdir('..')

            os.chdir('..')

        os.chdir('..')

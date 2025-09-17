import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Chemin vers le fichier Excel
file_path = 'C:/Users/dell/Downloads/climat.xlsx'  

# Lecture du fichier Excel
input_df = pd.read_excel(file_path, sheet_name='input')
input_df.columns = [
    "year","CO2_flux","CH4_flux","Gaz1_flux","Gaz2_flux","Gaz3_flux","CH4_to_CO2","CO2_AGWP","CH4_AGWP","CO2_AGTP","CH4_AGTP","Other_forcing"
]

P0=0.217
P1=0.224
P2=0.282
P3=0.276
CH4_to_CO2=1.375
life1_CO2=394.4
life2_CO2=36.54
life3_CO2=4.3
life_CH4=12.4
life_Gaz1=121
life_Gaz2=0.011
life_Gaz3=45
A_CO2=1.75e-15
A_CH4=2.11e-13
A_Gaz1=3.57e-13
A_Gaz2=-3.20e-10
A_Gaz3=1.07e-11
clim_sens1=0.631
clim_time1=8.4
clim_sens2=0.429
clim_time2=409.5
GWP_CH4=28.46
GWP_Gaz1=264.78
GWP_Gaz2=-38.38
GWP_Gaz3=4662.96
GTP_CH4=4.27
GTP_Gaz1=234.35
GTP_Gaz2=-5.29
GTP_Gaz3=2336.6
AGWP_CO2=9.17e-14
AGTP_CO2=5.465e-16
time_horizon=100
earth_area=5.1e+14
def mass0_CO2(input_df,P0):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass0_CO2'] = P0 * input_df.loc[index, 'CO2_flux']
        else:
            input_df.loc[index, 'mass0_CO2'] = P0 * (input_df.loc[index, 'CO2_flux'] + input_df.loc[index, 'CH4_to_CO2']) + input_df.loc[index - 1, 'mass0_CO2']
    return input_df
input_df = mass0_CO2(input_df,P0)


def mass1_CO2(input_df,P1):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass1_CO2'] = P1 * input_df.loc[index, 'CO2_flux']
        else:
            input_df.loc[index, 'mass1_CO2'] = P1 * (input_df.loc[index, 'CO2_flux'] + input_df.loc[index, 'CH4_to_CO2']) + (input_df.loc[index - 1, 'mass1_CO2']*np.exp(-1 / life1_CO2))
    return input_df                                                                                                              
input_df = mass1_CO2(input_df,P1)

def mass2_CO2(input_df,P2):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass2_CO2'] = P2 * input_df.loc[index, 'CO2_flux']
        else:
            input_df.loc[index, 'mass2_CO2'] = P2 * (input_df.loc[index, 'CO2_flux'] + input_df.loc[index, 'CH4_to_CO2']) + (input_df.loc[index - 1, 'mass2_CO2']*np.exp(-1 / life2_CO2))
    return input_df                                                                                                              
input_df = mass2_CO2(input_df,P2)


def mass3_CO2(input_df,P3):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass3_CO2'] = P3 * input_df.loc[index, 'CO2_flux']
        else:
            input_df.loc[index, 'mass3_CO2'] = P3 * (input_df.loc[index, 'CO2_flux'] + input_df.loc[index, 'CH4_to_CO2']) + (input_df.loc[index - 1, 'mass3_CO2']*np.exp(-1 / life3_CO2))
    return input_df                                                                                                              
input_df = mass3_CO2(input_df,P3)
    
def mass_in_atmosphere_CO2(input_df):
    input_df["mass_in_atmosphere_CO2"]=input_df["mass0_CO2"]+input_df["mass1_CO2"]+input_df["mass2_CO2"]+input_df["mass3_CO2"]
    return input_df
input_df=mass_in_atmosphere_CO2(input_df)


def mass_in_atmosphere_CH4(input_df,life_CH4):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass_in_atmosphere_CH4'] = input_df.loc[index, 'CH4_flux']
        else:
            input_df.loc[index, 'mass_in_atmosphere_CH4'] = input_df.loc[index, 'CH4_flux'] + (input_df.loc[index - 1, 'mass_in_atmosphere_CH4']*np.exp(-1 / life_CH4))
    return input_df                                                                                                              
input_df = mass_in_atmosphere_CH4(input_df,life_CH4)

def mass_in_atmosphere_Gaz1(input_df,life_Gaz1):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass_in_atmosphere_Gaz1'] = input_df.loc[index, 'Gaz1_flux']
        else:
            input_df.loc[index, 'mass_in_atmosphere_Gaz1'] = input_df.loc[index, 'Gaz1_flux'] + (input_df.loc[index - 1, 'mass_in_atmosphere_Gaz1']*np.exp(-1 / life_Gaz1))
    return input_df                                                                                                              
input_df = mass_in_atmosphere_Gaz1(input_df,life_Gaz1)

def mass_in_atmosphere_Gaz2(input_df,life_Gaz2):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass_in_atmosphere_Gaz2'] = input_df.loc[index, 'Gaz2_flux']
        else:
            input_df.loc[index, 'mass_in_atmosphere_Gaz2'] = input_df.loc[index, 'Gaz2_flux'] + (input_df.loc[index - 1, 'mass_in_atmosphere_Gaz2']*np.exp(-1 / life_Gaz2))
    return input_df                                                                                                              
input_df = mass_in_atmosphere_Gaz2(input_df,life_Gaz2)

def mass_in_atmosphere_gaz3(input_df,Gaz3):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'mass_in_atmosphere_Gaz3'] = input_df.loc[index, 'Gaz3_flux']
        else:
            input_df.loc[index, 'mass_in_atmosphere_Gaz3'] = input_df.loc[index, 'Gaz3_flux'] + (input_df.loc[index - 1, 'mass_in_atmosphere_Gaz3']*np.exp(-1 / life_Gaz3))
    return input_df                                                                                                              
input_df = mass_in_atmosphere_gaz3(input_df,life_Gaz3)

#Tracé du graphique
plt.figure(figsize=(10, 6))
plt.plot(input_df['year'], input_df['mass_in_atmosphere_CO2'], label='Carbon dioxide', color='blue')
plt.plot(input_df['year'], input_df['mass_in_atmosphere_CH4'], label='Methane', linestyle='dotted', color='green')
plt.plot(input_df['year'], input_df['mass_in_atmosphere_Gaz1'], label='Nitrous Oxide (gas1)', linestyle='dashed', color='purple')
plt.plot(input_df['year'], input_df['mass_in_atmosphere_Gaz2'], label='Sulphate - example (gas2)', linestyle='-', color='orange')
plt.plot(input_df['year'], input_df['mass_in_atmosphere_Gaz3'], label='CFC-11 (gas3)', linestyle='-.', color='red')

plt.xlabel('year')
plt.ylabel('kg')
plt.title('Mass in atmosphere')
plt.legend()
plt.grid(True)
plt.show()




def integrated_radiative_forcing_CO2(input_df,A_CO2,life1_CO2,life2_CO2,life3_CO2):
    for index in range(len(input_df)):
            if index == 0:
                input_df.loc[index, 'integrated_radiative_forcing_CO2'] = 0
            else:
                input_df.loc[index, 'integrated_radiative_forcing_CO2'] = input_df.loc[index - 1, 'integrated_radiative_forcing_CO2']+A_CO2*(input_df.loc[index - 1, 'mass0_CO2']+(input_df.loc[index - 1, 'mass0_CO2']*life1_CO2*(1-np.exp(-1 / life1_CO2)))+(input_df.loc[index - 1, 'mass1_CO2']*life2_CO2*(1-np.exp(-1 / life2_CO2)))+(input_df.loc[index - 1, 'mass3_CO2']*life3_CO2*(1-np.exp(-1 / life3_CO2))))
    return input_df
input_df = integrated_radiative_forcing_CO2(input_df,A_CO2,life1_CO2,life2_CO2,life3_CO2)

def integrated_radiative_forcing_CH4(input_df,A_CH4,life_CH4):
    input_df['mass_in_atmosphere_CH4'] = pd.to_numeric(input_df['mass_in_atmosphere_CH4'], errors='coerce')
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'integrated_radiative_forcing_CH4'] = 0
        else:
            input_df.loc[index, 'integrated_radiative_forcing_CH4']=input_df.loc[index - 1, 'integrated_radiative_forcing_CH4']+input_df.loc[index - 1, 'mass_in_atmosphere_CH4']*life_CH4*A_CH4*(1-np.exp(-1 / life_CH4))
    return input_df
input_df = integrated_radiative_forcing_CH4(input_df,A_CH4,life_CH4)

def integrated_radiative_forcing_Gaz1(input_df,A_Gaz1,life_Gaz1):
    input_df['mass_in_atmosphere_Gaz1'] = pd.to_numeric(input_df['mass_in_atmosphere_Gaz1'], errors='coerce')
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'integrated_radiative_forcing_Gaz1'] = 0
        else:
            input_df.loc[index, 'integrated_radiative_forcing_Gaz1']=input_df.loc[index - 1, 'integrated_radiative_forcing_Gaz1']+input_df.loc[index - 1, 'mass_in_atmosphere_Gaz1']*life_Gaz1*A_Gaz1*(1-np.exp(-1 / life_Gaz1))
    return input_df
input_df = integrated_radiative_forcing_Gaz1(input_df,A_Gaz1,life_Gaz1)


def integrated_radiative_forcing_Gaz2(input_df,A_Gaz1,life_Gaz2):
    input_df['mass_in_atmosphere_Gaz2'] = pd.to_numeric(input_df['mass_in_atmosphere_Gaz2'], errors='coerce')
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'integrated_radiative_forcing_Gaz2'] = 0
        else:
            input_df.loc[index, 'integrated_radiative_forcing_Gaz2']=input_df.loc[index - 1, 'integrated_radiative_forcing_Gaz2']+input_df.loc[index - 1, 'mass_in_atmosphere_Gaz2']*life_Gaz2*A_Gaz2*(1-np.exp(-1 / life_Gaz2))
    return input_df
input_df = integrated_radiative_forcing_Gaz2(input_df,A_Gaz2,life_Gaz2)

def integrated_radiative_forcing_Gaz3(input_df,A_Gaz3,life_Gaz3):
    input_df['mass_in_atmosphere_Gaz3'] = pd.to_numeric(input_df['mass_in_atmosphere_Gaz3'], errors='coerce')
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'integrated_radiative_forcing_Gaz3'] = 0
        else:
            input_df.loc[index, 'integrated_radiative_forcing_Gaz3']=input_df.loc[index - 1, 'integrated_radiative_forcing_Gaz3']+input_df.loc[index - 1, 'mass_in_atmosphere_Gaz3']*life_Gaz3*A_Gaz3*(1-np.exp(-1 / life_Gaz3))
    return input_df
input_df = integrated_radiative_forcing_Gaz3(input_df,A_Gaz3,life_Gaz3)

def Other_radfor(input_df,earth_area):
    input_df['Other_radfor']=input_df['Other_forcing']/earth_area
    return input_df
input_df=Other_radfor(input_df,earth_area)
# Calcul du forçage radiatif intégré total
input_df['integrated_radiative_forcing_total'] = (
    input_df['integrated_radiative_forcing_CO2'] +
    input_df['integrated_radiative_forcing_CH4'] +
    input_df['integrated_radiative_forcing_Gaz1'] +
    input_df['integrated_radiative_forcing_Gaz2'] +
    input_df['integrated_radiative_forcing_Gaz3']
)

# Tracé du graphique2
plt.figure(figsize=(10, 6))

plt.plot(input_df['year'], input_df['integrated_radiative_forcing_total'], label='Total', color='black')
plt.plot(input_df['year'], input_df['integrated_radiative_forcing_CO2'], label='Carbon dioxide', color='blue')
plt.plot(input_df['year'], input_df['integrated_radiative_forcing_CH4'], label='Methane', linestyle='dotted', color='green')
plt.plot(input_df['year'], input_df['integrated_radiative_forcing_Gaz1'], label='Nitrous Oxide (gas1)', linestyle='dashed', color='purple')
plt.plot(input_df['year'], input_df['integrated_radiative_forcing_Gaz2'], label='Sulphate - example (gas2)', linestyle='-', color='orange')
plt.plot(input_df['year'], input_df['integrated_radiative_forcing_Gaz3'], label='CFC-11 (gas3)', linestyle='-.', color='red')

plt.xlabel('year')
plt.ylabel('W * yr / m²')
plt.title('Integrated radiative forcing')
plt.legend()
plt.grid(True)
plt.show()

def CO2_temp_s1(input_df, A_CO2, clim_sens1, clim_time1, life1_CO2, life2_CO2, life3_CO2):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'CO2_temp_s1'] = 0
        else:
            input_df.loc[index, 'CO2_temp_s1'] = (
                A_CO2 * (
                    input_df.loc[index - 1, 'mass0_CO2'] * clim_sens1 * (1 - np.exp(-1 / clim_time1)) +
                    input_df.loc[index - 1, 'mass1_CO2'] * clim_sens1 * life1_CO2 / (life1_CO2 - clim_time1) * 
                    (np.exp(-1 / life1_CO2) - np.exp(-1 / clim_time1)) +
                    input_df.loc[index - 1, 'mass2_CO2'] * clim_sens1 * life2_CO2 / (life2_CO2 - clim_time1) * 
                    (np.exp(-1 / life2_CO2) - np.exp(-1 / clim_time1)) +
                    input_df.loc[index - 1, 'mass3_CO2'] * clim_sens1 * life3_CO2 / (life3_CO2 - clim_time1) * 
                    (np.exp(-1 / life3_CO2) - np.exp(-1 / clim_time1))
                ) + input_df.loc[index - 1, 'CO2_temp_s1'] * np.exp(-1 / clim_time1)
            )
    return input_df
input_df=CO2_temp_s1(input_df,A_CO2,clim_sens1,clim_time1,life1_CO2,life2_CO2,life3_CO2)

def CO2_temp_s2(input_df, A_CO2, clim_sens2, clim_time2, life1_CO2, life2_CO2, life3_CO2):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'CO2_temp_s2'] = 0
        else:
            input_df.loc[index, 'CO2_temp_s2'] = (
                A_CO2 * (
                    input_df.loc[index - 1, 'mass0_CO2'] * clim_sens2 * (1 - np.exp(-1 / clim_time2)) +
                    input_df.loc[index - 1, 'mass1_CO2'] * clim_sens2 * life1_CO2 / (life1_CO2 - clim_time2) * 
                    (np.exp(-1 / life1_CO2) - np.exp(-1 / clim_time2)) +
                    input_df.loc[index - 1, 'mass2_CO2'] * clim_sens2 * life2_CO2 / (life2_CO2 - clim_time2) * 
                    (np.exp(-1 / life2_CO2) - np.exp(-1 / clim_time2)) +
                    input_df.loc[index - 1, 'mass3_CO2'] * clim_sens2 * life3_CO2 / (life3_CO2 - clim_time2) * 
                    (np.exp(-1 / life3_CO2) - np.exp(-1 / clim_time2))
                ) + input_df.loc[index - 1, 'CO2_temp_s2'] * np.exp(-1 / clim_time2)
            )
    return input_df

input_df=CO2_temp_s2(input_df,A_CO2,clim_sens2,clim_time2,life1_CO2,life2_CO2,life3_CO2)

def CH4_temp_s1(input_df,A_CH4,clim_sens1,clim_time1,life_CH4):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'CH4_temp_s1'] = 0
        else:
            input_df.loc[index, 'CH4_temp_s1']=A_CH4*input_df.loc[index - 1, 'mass_in_atmosphere_CH4']*clim_sens1*life_CH4/(life_CH4-clim_time1)*(np.exp(-1/life_CH4)-np.exp(-1/clim_time1))+input_df.loc[index - 1, 'CH4_temp_s1']*np.exp(-1/clim_time1)
            
    return input_df
input_df=CH4_temp_s1(input_df,A_CH4,clim_sens1,clim_time1,life_CH4)

def CH4_temp_s2(input_df,A_CH4,clim_sens2,clim_time2,life_CH4):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'CH4_temp_s2'] = 0
        else:
            input_df.loc[index, 'CH4_temp_s2']=A_CH4*input_df.loc[index - 1, 'mass_in_atmosphere_CH4']*clim_sens2*life_CH4/(life_CH4-clim_time2)*(np.exp(-1/life_CH4)-np.exp(-1/clim_time2))+input_df.loc[index - 1, 'CH4_temp_s1']*np.exp(-1/clim_time2)
            
    return input_df
input_df=CH4_temp_s2(input_df,A_CH4,clim_sens2,clim_time2,life_CH4)

def Gaz1_temp_s1(input_df,A_Gaz1,clim_sens1,clim_time1,life_Gaz1):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz1_temp_s1'] = 0
        else:
            input_df.loc[index, 'Gaz1_temp_s1']=A_Gaz1*input_df.loc[index - 1, 'mass_in_atmosphere_Gaz1']*clim_sens1*life_Gaz1/(life_Gaz1-clim_time1)*(np.exp(-1/life_Gaz1)-np.exp(-1/clim_time1))+input_df.loc[index - 1, 'Gaz1_temp_s1']*np.exp(-1/clim_time1)
            
    return input_df
input_df=Gaz1_temp_s1(input_df,A_Gaz1,clim_sens1,clim_time1,life_Gaz1)

def Gaz1_temp_s2(input_df,A_Gaz1,clim_sens2,clim_time2,life_Gaz1):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz1_temp_s2'] = 0
        else:
            input_df.loc[index, 'Gaz1_temp_s2']=A_Gaz1*input_df.loc[index - 1, 'mass_in_atmosphere_Gaz1']*clim_sens2*life_Gaz1/(life_Gaz1-clim_time2)*(np.exp(-1/life_Gaz1)-np.exp(-1/clim_time2))+input_df.loc[index - 1, 'Gaz1_temp_s2']*np.exp(-1/clim_time2)
            
    return input_df
input_df=Gaz1_temp_s2(input_df,A_Gaz1,clim_sens2,clim_time2,life_Gaz1)

def Gaz2_temp_s1(input_df,A_Gaz2,clim_sens1,clim_time1,life_Gaz2):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz2_temp_s1'] = 0
        else:
            input_df.loc[index, 'Gaz2_temp_s1']=A_Gaz2*input_df.loc[index - 1, 'mass_in_atmosphere_Gaz2']*clim_sens1*life_Gaz2/(life_Gaz2-clim_time1)*(np.exp(-1/life_Gaz2)-np.exp(-1/clim_time1))+input_df.loc[index - 1, 'Gaz2_temp_s1']*np.exp(-1/clim_time1)
            
    return input_df
input_df=Gaz2_temp_s1(input_df,A_Gaz2,clim_sens1,clim_time1,life_Gaz2)

def Gaz2_temp_s2(input_df,A_Gaz2,clim_sens2,clim_time2,life_Gaz2):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz2_temp_s2'] = 0
        else:
            input_df.loc[index, 'Gaz2_temp_s2']=A_Gaz2*input_df.loc[index - 1, 'mass_in_atmosphere_Gaz2']*clim_sens2*life_Gaz2/(life_Gaz2-clim_time2)*(np.exp(-1/life_Gaz2)-np.exp(-1/clim_time2))+input_df.loc[index - 1, 'Gaz2_temp_s2']*np.exp(-1/clim_time2)
            
    return input_df
input_df=Gaz2_temp_s2(input_df,A_Gaz2,clim_sens2,clim_time2,life_Gaz2)

def Gaz3_temp_s1(input_df,A_Gaz3,clim_sens1,clim_time1,life_Gaz3):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz3_temp_s1'] = 0
        else:
            input_df.loc[index, 'Gaz3_temp_s1']=A_Gaz3*input_df.loc[index - 1, 'mass_in_atmosphere_Gaz3']*clim_sens1*life_Gaz3/(life_Gaz3 - clim_time1)*(np.exp(-1/life_Gaz3)-np.exp(-1/clim_time1))+input_df.loc[index - 1, 'Gaz3_temp_s1']*np.exp(-1/clim_time1)
            
    return input_df
input_df=Gaz3_temp_s1(input_df,A_Gaz3,clim_sens1,clim_time1,life_Gaz3)

def Gaz3_temp_s2(input_df,A_Gaz3,clim_sens2,clim_time2,life_Gaz3):
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz3_temp_s2'] = 0
        else:
            input_df.loc[index, 'Gaz3_temp_s2']=A_Gaz3*input_df.loc[index - 1, 'mass_in_atmosphere_Gaz3']*clim_sens2*life_Gaz3/(life_Gaz3-clim_time2)*(np.exp(-1/life_Gaz3)-np.exp(-1/clim_time2))+input_df.loc[index - 1, 'Gaz3_temp_s2']*np.exp(-1/clim_time2)
            
    return input_df
input_df=Gaz3_temp_s2(input_df,A_Gaz3,clim_sens2,clim_time2,life_Gaz3)

def Temperature_change_CO2(input_df):
    input_df['Temperature_change_CO2']=input_df['CO2_temp_s1']+input_df['CO2_temp_s2']
    return input_df
input_df=Temperature_change_CO2(input_df)

def Temperature_change_CH4(input_df):
    input_df['Temperature_change_CH4']=input_df['CH4_temp_s1']+input_df['CH4_temp_s2']
    return input_df
input_df=Temperature_change_CH4(input_df)

def Temperature_change_Gaz1(input_df):
    input_df['Temperature_change_Gaz1']=input_df['Gaz1_temp_s1']+input_df['Gaz1_temp_s2']
    return input_df
input_df=Temperature_change_Gaz1(input_df)


def Temperature_change_Gaz2(input_df):
    input_df['Temperature_change_Gaz2']=input_df['Gaz2_temp_s1']+input_df['Gaz2_temp_s2']
    return input_df
input_df=Temperature_change_Gaz2(input_df)

def Temperature_change_Gaz3(input_df):
    input_df['Temperature_change_Gaz3']=input_df['Gaz3_temp_s1']+input_df['Gaz3_temp_s2']
    return input_df
input_df=Temperature_change_Gaz3(input_df)


input_df['Temperature_change_total'] = (
    input_df['Temperature_change_CO2'] +
    input_df['Temperature_change_CH4'] +
    input_df['Temperature_change_Gaz1'] +
    input_df['Temperature_change_Gaz2'] +
    input_df['Temperature_change_Gaz3']
)
#Tracé du graphe 3
plt.figure(figsize=(10, 6))
plt.plot(input_df['year'], input_df['Temperature_change_total'], label='Total', color='black')
plt.plot(input_df['year'], input_df['Temperature_change_CO2'], label='Carbon dioxide', color='blue')
plt.plot(input_df['year'], input_df['Temperature_change_CH4'], label='Methane', linestyle='dotted', color='cyan')
plt.plot(input_df['year'], input_df['Temperature_change_Gaz1'], label='Nitrous Oxide (gas1)', linestyle='dashed', color='purple')
plt.plot(input_df['year'], input_df['Temperature_change_Gaz2'], label='Sulphate - example (gas2)', linestyle='-', color='orange')
plt.plot(input_df['year'], input_df['Temperature_change_Gaz3'], label='CFC-11 (gas3)', linestyle='-.', color='red')

plt.xlabel('year')
plt.ylabel('ΔK')
plt.title('Temperature change effect')
plt.legend()
plt.grid(True)
plt.show()



import pandas as pd

def CO2_net(input_df):
    input_df['CO2_net'] = 0  
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'CO2_net'] = input_df.loc[index, 'CO2_flux']
        else:
            input_df.loc[index, 'CO2_net'] = input_df.loc[index, 'CO2_flux'] + input_df.loc[index - 1, 'CO2_net']
    return input_df

def CH4_net(input_df):
    input_df['CH4_net'] = 0  
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'CH4_net'] = input_df.loc[index, 'CH4_flux']
        else:
            input_df.loc[index, 'CH4_net'] = input_df.loc[index, 'CH4_flux'] + input_df.loc[index - 1, 'CH4_net']
    return input_df

def Gaz1_net(input_df):
    input_df['Gaz1_net'] = 0 
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz1_net'] = input_df.loc[index, 'Gaz1_flux']
        else:
            input_df.loc[index, 'Gaz1_net'] = input_df.loc[index, 'Gaz1_flux'] + input_df.loc[index - 1, 'Gaz1_net']
    return input_df

def Gaz2_net(input_df):
    input_df['Gaz2_net'] = 0 
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz2_net'] = input_df.loc[index, 'Gaz2_flux']
        else:
            input_df.loc[index, 'Gaz2_net'] = input_df.loc[index, 'Gaz2_flux'] + input_df.loc[index - 1, 'Gaz2_net']
    return input_df

def Gaz3_net(input_df):
    input_df['Gaz3_net'] = 0  
    for index in range(len(input_df)):
        if index == 0:
            input_df.loc[index, 'Gaz3_net'] = input_df.loc[index, 'Gaz3_flux']
        else:
            input_df.loc[index, 'Gaz3_net'] = input_df.loc[index, 'Gaz3_flux'] + input_df.loc[index - 1, 'Gaz3_net']
    return input_df

input_df = CO2_net(input_df)
input_df = CH4_net(input_df)
input_df = Gaz1_net(input_df)
input_df = Gaz2_net(input_df)
input_df = Gaz3_net(input_df)

def Int_radiative_forcing_GWP_with_sliding_time_horizon_year_time_horizon(input_df,GWP_CH4,GWP_Gaz1,GWP_Gaz2,GWP_Gaz3):
    input_df['A']=input_df['CO2_net']+input_df['CH4_net']*GWP_CH4+input_df['Gaz1_net']*GWP_Gaz1+input_df['Gaz2_net']*GWP_Gaz2+input_df['Gaz3_net']*GWP_Gaz3
    return input_df
input_df=Int_radiative_forcing_GWP_with_sliding_time_horizon_year_time_horizon(input_df,GWP_CH4,GWP_Gaz1,GWP_Gaz2,GWP_Gaz3)

def Temp_change_GTP_with_sliding_time_horizon_year_time_horizon(input_df,GTP_CH4,GTP_Gaz1,GTP_Gaz2,GTP_Gaz3):
    input_df['B']=input_df['CO2_net']+input_df['CH4_net']*GTP_CH4+input_df['Gaz1_net']*GTP_Gaz1+input_df['Gaz2_net']*GTP_Gaz2+input_df['Gaz3_net']*GTP_Gaz3
    return input_df
input_df=Temp_change_GTP_with_sliding_time_horizon_year_time_horizon(input_df,GTP_CH4,GTP_Gaz1,GTP_Gaz2,GTP_Gaz3)


def Int_radiative_forcing_Effect_by_that_year_expressed_CO2_effect_by_that_year(input_df):
    input_df['C']=input_df['integrated_radiative_forcing_total']/input_df['CO2_AGWP']
    return input_df
input_df = Int_radiative_forcing_Effect_by_that_year_expressed_CO2_effect_by_that_year(input_df)


def Temp_change_Effect_by_that_year_expressed_as_CO2_effect_by_that_year(input_df):
    input_df['D']=input_df['Temperature_change_total']/input_df['CO2_AGTP']
    return input_df
input_df=Temp_change_Effect_by_that_year_expressed_as_CO2_effect_by_that_year(input_df)

def Int_radiative_forcing_Effect_by_that_year_expressed_CO2_effect_by_year_time_horizon(input_df,AGWP_CO2):
    input_df['E']=input_df['integrated_radiative_forcing_total']/AGWP_CO2
    return input_df
input_df=Int_radiative_forcing_Effect_by_that_year_expressed_CO2_effect_by_year_time_horizon(input_df,AGWP_CO2)

def Temp_change_Effect_by_that_year_expressed_CO2_effect_by_year_time_horizon(input_df,AGTP_CO2):
    input_df['F']=input_df['Temperature_change_total']/AGTP_CO2
    return input_df
input_df=Temp_change_Effect_by_that_year_expressed_CO2_effect_by_year_time_horizon(input_df,AGTP_CO2)

def AGWP_gaz1(input_df,A_Gaz1,life_Gaz1):
    input_df['AGWP_gaz1']=A_Gaz1*life_Gaz1*(1-np.exp(-input_df['year']/life_Gaz1))
    return input_df
input_df=AGWP_gaz1(input_df,A_Gaz1,life_Gaz1)

def AGWP_gaz2(input_df,A_Gaz2,life_Gaz2):
    input_df['AGWP_gaz2']=A_Gaz2*life_Gaz2*(1-np.exp(-input_df['year']/life_Gaz2))
    return input_df
input_df=AGWP_gaz2(input_df,A_Gaz2,life_Gaz2)

def AGWP_gaz3(input_df,A_Gaz3,life_Gaz3):
    input_df['AGWP_gaz3']=A_Gaz3*life_Gaz3*(1-np.exp(-input_df['year']/life_Gaz3))
    return input_df
input_df=AGWP_gaz3(input_df,A_Gaz3,life_Gaz3)
#print(input_df[["AGWP_gaz1","AGWP_gaz2","AGWP_gaz3"]].head(15))

def AGTP_gaz1(input_df,A_Gaz1,life_Gaz1,clim_sens1,clim_sens2,clim_time1,clim_time2):
    input_df['AGTP_gaz1']=A_Gaz1*(life_Gaz1*clim_sens1/(life_Gaz1-clim_time1)*(np.exp(-input_df['year']/life_Gaz1)-np.exp(-input_df['year']/clim_time1))
                               +life_Gaz1*clim_sens2/(life_Gaz1-clim_time2)*(np.exp(-input_df['year']/life_Gaz1)-np.exp(-input_df['year']/clim_time2)))
    return input_df
input_df=AGTP_gaz1(input_df,A_Gaz1,life_Gaz1,clim_sens1,clim_sens2,clim_time1,clim_time2)


def AGTP_gaz2(input_df,A_Gaz2,life_Gaz2,clim_sens1,clim_sens2,clim_time1,clim_time2):
    input_df['AGTP_gaz2']=A_Gaz2*(life_Gaz2*clim_sens1/(life_Gaz2-clim_time1)*(np.exp(-input_df['year']/life_Gaz2)-np.exp(-input_df['year']/clim_time1))
                               +life_Gaz2*clim_sens2/(life_Gaz2-clim_time2)*(np.exp(-input_df['year']/life_Gaz2)-np.exp(-input_df['year']/clim_time2)))
    return input_df
input_df=AGTP_gaz2(input_df,A_Gaz2,life_Gaz2,clim_sens1,clim_sens2,clim_time1,clim_time2)

def AGTP_gaz3(input_df,A_Gaz3,life_Gaz3,clim_sens1,clim_sens2,clim_time1,clim_time2):
    input_df['AGTP_gaz3']=A_Gaz3*(life_Gaz3*clim_sens1/(life_Gaz3-clim_time1)*(np.exp(-input_df['year']/life_Gaz3)-np.exp(-input_df['year']/clim_time1))
                               +life_Gaz3*clim_sens2/(life_Gaz3-clim_time2)*(np.exp(-input_df['year']/life_Gaz3)-np.exp(-input_df['year']/clim_time2)))
    return input_df
input_df=AGTP_gaz3(input_df,A_Gaz3,life_Gaz3,clim_sens1,clim_sens2,clim_time1,clim_time2)

#print(input_df[["AGTP_gaz1","AGTP_gaz2","AGTP_gaz3"]].head(15))

def years_to_horizon(input_df, time_horizon):
    input_df['years_to_horizon'] = 0
    mask = input_df['year'] <= time_horizon
    input_df.loc[mask, 'years_to_horizon'] = time_horizon - input_df['year']
    return input_df
input_df = years_to_horizon(input_df, time_horizon)

def CO2_AGWP_in_reverse_order(input_df, time_horizon):
    input_df['CO2_AGWP_in_reverse_order'] = 0
    
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['CO2_AGWP']))
    input_df.loc[valid_indices, 'CO2_AGWP_in_reverse_order'] = input_df['CO2_AGWP'].iloc[indices[valid_indices]].values
    return input_df
input_df = CO2_AGWP_in_reverse_order(input_df, time_horizon)

def CO2_AGTP_in_reverse_order(input_df, time_horizon):
    input_df['CO2_AGTP_in_reverse_order'] = 0
    
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['CO2_AGTP']))
    input_df.loc[valid_indices, 'CO2_AGTP_in_reverse_order'] = input_df['CO2_AGTP'].iloc[indices[valid_indices]].values
    return input_df
input_df = CO2_AGTP_in_reverse_order(input_df, time_horizon)

def CH4_AGWP_in_reverse_order(input_df, time_horizon):
    input_df['CH4_AGWP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['CH4_AGWP']))
    input_df.loc[valid_indices, 'CH4_AGWP_in_reverse_order'] = input_df['CH4_AGWP'].iloc[indices[valid_indices]].values
    return input_df
input_df = CH4_AGWP_in_reverse_order(input_df, time_horizon)

def CH4_AGTP_in_reverse_order(input_df, time_horizon):
    input_df['CH4_AGTP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['CH4_AGTP']))
    input_df.loc[valid_indices, 'CH4_AGTP_in_reverse_order'] = input_df['CH4_AGTP'].iloc[indices[valid_indices]].values
    return input_df
input_df = CH4_AGTP_in_reverse_order(input_df, time_horizon)


def Gaz1_AGWP_in_reverse_order(input_df, time_horizon):
    input_df['Gaz1_AGWP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['AGWP_gaz1']))
    input_df.loc[valid_indices, 'Gaz1_AGWP_in_reverse_order'] = input_df['AGWP_gaz1'].iloc[indices[valid_indices]].values
    return input_df
input_df = Gaz1_AGWP_in_reverse_order(input_df, time_horizon)

def Gaz1_AGTP_in_reverse_order(input_df, time_horizon):
    input_df['Gaz1_AGTP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['AGTP_gaz1']))
    input_df.loc[valid_indices, 'Gaz1_AGTP_in_reverse_order'] = input_df['AGTP_gaz1'].iloc[indices[valid_indices]].values
    return input_df
input_df = Gaz1_AGTP_in_reverse_order(input_df, time_horizon)


def Gaz2_AGWP_in_reverse_order(input_df, time_horizon):
    input_df['Gaz2_AGWP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['AGWP_gaz2']))
    input_df.loc[valid_indices, 'Gaz2_AGWP_in_reverse_order'] = input_df['AGWP_gaz2'].iloc[indices[valid_indices]].values
    return input_df
input_df = Gaz2_AGWP_in_reverse_order(input_df, time_horizon)

def Gaz2_AGTP_in_reverse_order(input_df, time_horizon):
    input_df['Gaz2_AGTP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['AGTP_gaz2']))
    input_df.loc[valid_indices, 'Gaz2_AGTP_in_reverse_order'] = input_df['AGTP_gaz2'].iloc[indices[valid_indices]].values
    return input_df
input_df = Gaz2_AGTP_in_reverse_order(input_df, time_horizon)

def Gaz3_AGWP_in_reverse_order(input_df, time_horizon):
    input_df['Gaz3_AGWP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['AGWP_gaz3']))
    input_df.loc[valid_indices, 'Gaz3_AGWP_in_reverse_order'] = input_df['AGWP_gaz3'].iloc[indices[valid_indices]].values
    return input_df
input_df = Gaz3_AGWP_in_reverse_order(input_df, time_horizon)

def Gaz3_AGTP_in_reverse_order(input_df, time_horizon):
    input_df['Gaz3_AGTP_in_reverse_order'] = 0
    indices = time_horizon - input_df['year']
    valid_indices = (indices >= 0) & (indices < len(input_df['AGTP_gaz3']))
    input_df.loc[valid_indices, 'Gaz3_AGTP_in_reverse_order'] = input_df['AGTP_gaz3'].iloc[indices[valid_indices]].values
    return input_df
input_df = Gaz3_AGTP_in_reverse_order(input_df, time_horizon)

def Other_effects_temperature_factor(input_df,clim_sens1,clim_time1,clim_sens2,clim_time2):
    input_df['Other_effects_temperature_factor']=(clim_sens1*(np.exp((1-input_df['years_to_horizon'])/clim_time1)-np.exp(-input_df['years_to_horizon']/clim_time1))
                                                  +clim_sens2*(np.exp((1-input_df['years_to_horizon'])/clim_time2)-np.exp(-input_df['years_to_horizon']/clim_time2)))
    return input_df
input_df=Other_effects_temperature_factor(input_df,clim_sens1,clim_time1,clim_sens2,clim_time2)

def Int_radiative_forcing_Effect_by_year_100_time_horizon_expressed_CO2_effect_by_year_100_time_horizon(input_df,AGWP_CO2):
    input_df['F1']=(input_df['CO2_flux']*input_df['CO2_AGWP_in_reverse_order']+input_df['CH4_flux']*input_df['CH4_AGWP_in_reverse_order']+input_df['Gaz1_flux']*input_df['Gaz1_AGWP_in_reverse_order']+input_df['Gaz2_flux']*input_df['Gaz2_AGWP_in_reverse_order']+input_df['Gaz3_flux']*input_df['Gaz3_AGWP_in_reverse_order']+(input_df['Other_radfor']))/AGWP_CO2
    return input_df
input_df=Int_radiative_forcing_Effect_by_year_100_time_horizon_expressed_CO2_effect_by_year_100_time_horizon(input_df,AGWP_CO2)


def Temp_change_Effect_by_year_100_time_horizon_expressed_CO2_effect_by_year_100_time_horizon(input_df,AGTP_CO2):
    input_df['F2']=(input_df['CO2_flux']*input_df['CO2_AGTP_in_reverse_order']+input_df['CH4_flux']*input_df['CH4_AGTP_in_reverse_order']+input_df['Gaz1_flux']*input_df['Gaz1_AGTP_in_reverse_order']+input_df['Gaz2_flux']*input_df['Gaz2_AGTP_in_reverse_order']+input_df['Gaz3_flux']*input_df['Gaz3_AGTP_in_reverse_order']+(input_df['Other_radfor']*input_df['Other_effects_temperature_factor']))/AGTP_CO2
    return input_df
input_df=Temp_change_Effect_by_year_100_time_horizon_expressed_CO2_effect_by_year_100_time_horizon(input_df,AGTP_CO2)

#Tracé graphe 4:
plt.figure(figsize=(10, 6))
plt.plot(input_df['year'], input_df['A'], label='Int. radiative forcing - GWP with sliding 100 year time-horizon', color='green')
plt.plot(input_df['year'], input_df['B'], label='Temp. change - GTP with sliding 100 year time-horizon', color='orange')
plt.plot(input_df['year'], input_df['C'], label='Int. radiative forcing - Effect by that year expressed as CO2 effect by that year', color='green', linestyle='dotted')
plt.plot(input_df['year'], input_df['D'], label='Temp. change - Effect by that year expressed as CO2 effect by that year', color='orange', linestyle='dotted')
plt.plot(input_df['year'], input_df['E'], label='Int. radiative forcing - Effect by that year expressed as CO2 effect by year-100', color='green', linestyle='dashed')
plt.plot(input_df['year'], input_df['F'], label='Temp. change - Effect by that year expressed as CO2 effect by year-100', color='orange', linestyle='dashed')
plt.plot(input_df['year'], input_df['F1'], label='Int. radiative forcing - Effect by year-100 expressed as CO2 effect by year-100', color='green', linestyle='dashdot')
plt.plot(input_df['year'], input_df['F2'], label='Temp. change - Effect by year-100 expressed as CO2 effect by year-100', color='orange', linestyle='dashdot')
plt.xlabel('Year')
plt.ylabel('kg CO2e')
plt.title('CO2-equivalence assessed by different approaches')
plt.legend()
plt.grid(True)
plt.show()

# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 16:09:10 2025

@author: Carlos Gil
"""
import string


list = '''
'linfocito' 'Monocito' 'Neutrofilo' 'Neutrofilo' 'Neutrofilo' 'Monocito' 
'linfocito' 'Eosinofilo' 'Monocito' 'Monocito' 'Neutrofilo' 'Neutrofilo' 'Neutrofilo' 
'linfocito' 'linfocito' 'Monocito' 'Neutrofilo' ' Monocito' 'Neutrófilo' 'Neutrofilo' 
'Neutrofilo' 'Neutrofilo' 'linfocito' 'linfocito' 'Neutrofilo' 'Neutrofilo' 'Monocito' 
'linfocito' 'Monocito' 'Basofilo' 'Neutrofilo''Neutrofilo' 'Neutrofilo' 'linfocito' 
'Neutrofilo' 'Neutrofilo' 'Monocito' 'linfocito' 'linfocito' 'linfocito' 
'Neutrofilo' 'Neutrofilo' 'Neutrofilo' 'linfocito' 'linfocito' 'linfocito' 'Monocito' 
'Neutrofilo' 'Neutrofilo' 'linfocito' 'Monocito' 'linfocito' 'Monocito' 'Monocito' 
'linfocito' 'linfocito' 'linfocito' 'Monocito' 'Neutrofilo' 'Neutrofilo' 'Neutrofilo'
'Monocito' 'linfocito' 'linfocito' 'Monocito' 'linfocito' 'Neutrofilo' 'Neutrofilo' 
'linfocito' 'Neutrofilo' 'linfocito' 'Neutrofilo' 
'Neutrofilo' 'Monocito' 'Neutrofilo' 'linfocito' 'Neutrofilo' 'Monocito' 'linfocito'
'Neutrofilo' 'linfocito' 'Neutrofilo' 'linfocito' 'Neutrofilo' 'linfocito' 'linfocito' 
'linfocito' 'Neutrofilo' 'Neutrofilo' 'Neutrofilo' 'linfocito' 'Neutrofilo' 'Eosinofilo'
'linfocito' 'Neutrofilo' 'Neutrofilo' 'Monocito' 'Monocito' 'linfocito' 'linfocito' 
'Neutrofilo'
'''


L_cell_count = list.count('linfocito')
print('La cuenta de lifocitos es', L_cell_count)

M_cell_count = list.count('Monocito')
print('La cuenta de Monocitos es', M_cell_count)

N_cell_count = list.count('Neutrofilo')
print('La cuenta de Neutrofilos es', N_cell_count)

B_cell_count = list.count('Basofilo')
print('La cuenta de Basofilos es', B_cell_count)

E_cell_count = list.count('Eosinofilo')
print('La cuenta de Eosinofilos es', E_cell_count)


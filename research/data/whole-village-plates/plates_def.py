"""The plates measured. book b4 = The Luminous Ground (Book 4), chapter 7; b3 = A Vision of a Living World (Book 3), chapter 19.
page = pdf page, box = index found by detect.py. 'said' = the amounts Alexander himself gives in the text, where he gives them.
light=False marks the two plates he shows as NOT having inner light."""
PLATES = [
 # the five he counts himself (property 1, hierarchy of colours), plus the Emperor's Tent (counted under property 3)
 dict(id='inca', book='b4', page=194, box=0, mode='cut', title='Inca feather textile', where='Book 4, p. 174', said=[('red', 70), ('yellow', 25), ('blue', 5)]),
 dict(id='kimono', book='b4', page=195, box=0, mode='cut', title='Japanese kimono', where='Book 4, p. 175', said=[('red', 75), ('off-white', 19), ('black', 4), ('yellow and pink', 1)]),
 dict(id='matisse-cafe', book='b4', page=196, box=0, title='Matisse, Arab Coffee House', where='Book 4, p. 176', said=[('green', 66), ('white', 23), ('ochre', 9), ('black', 2)]),
 dict(id='timur', book='b4', page=197, box=0, title='Persian miniature, Timur enters Samarkand, Shiraz 1434', where='Book 4, p. 177', crop=[0, .13, .76, 1], said=[('light yellow-brown', 50), ('red', 20), ('grey-green', 10), ('bright blue', 7), ('dark reds', 5), ('violet black', 4), ('yellow orange', 3), ('green', 1)]),
 dict(id='stgall', book='b4', page=198, box=0, title='Medieval illumination, St. Gall Psalter', where='Book 4, p. 178', said=[('red', 75), ('pale violet', 20), ('pale golden yellow', 5)]),
 dict(id='tent', book='b4', page=209, box=0, title="Turkish miniature, The Emperor's Tent, 16th century", where='Book 4, p. 189', said=[('soft green', 50), ('strong red', 15), ('pale purple', 15), ('white', 10), ('light blue', 4), ('brown', 2)]),
 # inner light, yes and no (his own paired comparisons)
 dict(id='tibet-wall', book='b4', page=181, box=0, title='Painted walls, Drepung Monastery, Tibet', where='Book 4, p. 161'),
 dict(id='derain-park', book='b4', page=182, box=0, title='Derain, Hyde Park', where='Book 4, p. 162'),
 dict(id='interior-no', book='b4', page=182, box=1, title='Interior he says has NO inner light', where='Book 4, p. 162', light=False),
 dict(id='konya-tile', book='b4', page=183, box=0, title='Tilework, Sircali Medrese, Konya, 13th century', where='Book 4, p. 163'),
 dict(id='tile-no', book='b4', page=183, box=1, title='16th-century tile panel he says has NO inner light', where='Book 4, p. 163', light=False),
 dict(id='matisse-studio', book='b4', page=184, box=0, title="Matisse, Corner of the Artist's Studio", where='Book 4, p. 164'),
 dict(id='willibrord', book='b4', page=185, box=0, title='Gospels of St. Willibrord', where='Book 4, p. 165'),
 dict(id='greek-wall', book='b4', page=186, box=1, title='Painted wall and sea, a Greek island', where='Book 4, p. 166'),
 dict(id='prayer-carpet', book='b4', page=187, box=0, mode='cut', title='Turkish prayer carpet, 17th century', where='Book 4, p. 167'),
 dict(id='shahnama', book='b4', page=188, box=0, title='Persian miniature, Shah-nama, Herat 1440', where='Book 4, p. 168'),
 dict(id='bonnard-terrace', book='b4', page=189, box=0, title='Bonnard, The Terrace at Vernon', where='Book 4, p. 169'),
 dict(id='turkestan', book='b4', page=190, box=0, title='Carpet fragment from Turkestan', where='Book 4, p. 170'),
 # property 2, colours create light together
 dict(id='konya-tile2', book='b4', page=199, box=0, title='Tilework, Sircali Medrese, Konya (yellow and blue)', where='Book 4, p. 179'),
 dict(id='mme-matisse', book='b4', page=200, box=0, title='Matisse, Madame Matisse', where='Book 4, p. 180'),
 dict(id='keyhole', book='b4', page=201, box=0, mode='cut', title='Anatolian keyhole carpet, 17th century', where='Book 4, p. 181'),
 dict(id='town', book='b4', page=203, box=0, title='Turkish miniature of a town, 15th century', where='Book 4, p. 183'),
 dict(id='mayan-wall', book='b4', page=204, box=0, title='Mayan painted wall, Mexico', where='Book 4, p. 184'),
 # property 3, dark and light
 dict(id='lion', book='b4', page=206, box=0, title='Lion eating bull, Persian, 15th century', where='Book 4, p. 186'),
 dict(id='navajo', book='b4', page=207, box=0, mode='cut', title='Navajo blanket, c. 1880', where='Book 4, p. 187'),
 dict(id='angelico-grain', book='b4', page=208, box=1, title='Fra Angelico, Shipment of Grain', where='Book 4, p. 188'),
 dict(id='ladik', book='b4', page=210, box=0, mode='cut', title='Ladik prayer rug, 18th century', where='Book 4, p. 190'),
 # property 4, mutual embedding
 dict(id='garden-carpet', book='b4', page=213, box=0, mode='cut', title='Persian garden carpet, 17th century', where='Book 4, p. 193'),
 dict(id='kells', book='b4', page=214, box=0, title='The Book of Kells', where='Book 4, p. 194'),
 dict(id='bonnard-dining', book='b4', page=215, box=0, title='Bonnard, Dining Room on the Garden', where='Book 4, p. 195'),
 # property 6, linked pairs
 dict(id='lady', book='b4', page=217, box=0, title='Persian miniature, lady, 16th century', where='Book 4, p. 197'),
 dict(id='nasturtiums', book='b4', page=218, box=0, title='Matisse, Nasturtiums and the Dance', where='Book 4, p. 198'),
 dict(id='indian', book='b4', page=220, box=0, title='Indian miniature', where='Book 4, p. 200'),
 # property 5, boundaries and hairlines
 dict(id='meshed-tile', book='b4', page=221, box=0, title='Tilework, Gawhar Shad Mosque, Meshed', where='Book 4, p. 201'),
 dict(id='odalisque', book='b4', page=222, box=0, title='Matisse, Odalisque in Red Trousers', where='Book 4, p. 202'),
 dict(id='ushak', book='b4', page=223, box=0, mode='cut', title='Ushak white-field carpet, 16th century', where='Book 4, p. 203'),
 # property 7, families
 dict(id='bonnard-fruit', book='b4', page=226, box=0, title='Bonnard, Nature Morte aux Fruits', where='Book 4, p. 206'),
 dict(id='durrow', book='b4', page=227, box=0, title='The Book of Durrow', where='Book 4, p. 207'),
 dict(id='giotto-egypt', book='b4', page=228, box=0, title='Giotto, Flight into Egypt (detail)', where='Book 4, p. 208'),
 dict(id='tepotzotlan', book='b4', page=229, box=0, title='Church in Tepotzotlan', where='Book 4, p. 209'),
 # property 8, variation
 dict(id='giotto-francis', book='b4', page=231, box=0, title='Giotto, Confirmation of the Rule', where='Book 4, p. 211'),
 dict(id='vuillard', book='b4', page=232, box=1, title='Vuillard, Mother and Child', where='Book 4, p. 212'),
 dict(id='bronze', book='b4', page=234, box=0, title='Chinese bronze', where='Book 4, p. 214'),
 # property 9, clarity of single colours
 dict(id='shaker', book='b4', page=235, box=0, title='Shaker boxes', where='Book 4, p. 215'),
 dict(id='gauguin', book='b4', page=236, box=0, title='Gauguin, Anna the Javanese', where='Book 4, p. 216'),
 dict(id='angelico-innocents', book='b4', page=239, box=0, title='Fra Angelico, Massacre of the Innocents (detail)', where='Book 4, p. 219'),
 # property 10, subdued brilliance
 dict(id='lorsch', book='b4', page=240, box=0, title='Fresco, Abbey Gateway, Lorsch, 8th century', where='Book 4, p. 220'),
 dict(id='mountains', book='b4', page=241, box=0, title='Persian miniature, Mountains and Streams, Bihbahan 1398', where='Book 4, p. 221'),
 dict(id='piero-sheba', book='b4', page=242, box=0, title='Piero della Francesca, Solomon and the Queen of Sheba', where='Book 4, p. 222'),
 dict(id='isfahan-tile', book='b4', page=243, box=0, title='Mosaic tile panel, Darb-i-Kushk, Isfahan', where='Book 4, p. 223'),
 dict(id='palumbo', book='b4', page=244, box=0, title='Hotel Palumbo, Ravello', where='Book 4, p. 224'),
 dict(id='bonnard-martha', book='b4', page=245, box=0, title='Bonnard, Martha in a Red Blouse', where='Book 4, p. 225'),
 dict(id='bonnard-gate', book='b4', page=246, box=0, title='Bonnard, Garden Gate of the Villa Bosquet', where='Book 4, p. 226'),
 # property 11, geometry
 dict(id='sower', book='b4', page=247, box=0, title='Van Gogh, The Sower', where='Book 4, p. 227'),
 dict(id='yuruk', book='b4', page=248, box=0, mode='cut', title='Anatolian Yuruk carpet', where='Book 4, p. 228'),
 dict(id='dish', book='b4', page=248, box=1, mode='cut', title='Turkish dish, 16th century', where='Book 4, p. 228'),
 dict(id='beijing', book='b4', page=249, box=0, title='Red and gilded arch, Imperial City, Beijing', where='Book 4, p. 229'),
 dict(id='bistami', book='b4', page=255, box=0, title='Blue tile and brown brick, Sanctuary of Bayazid Bistami', where='Book 4, p. 235'),
]

# Book 3, chapter 19: Alexander's own buildings and mock-ups
PLATES += [
 dict(id='b3-martinez', book='b3', page=633, box=0, title='The Martinez house, Alexander 1984', where='Book 3, p. 619'),
 dict(id='b3-linz', book='b3', page=635, box=0, title='Hand-painted interior of the Linz Cafe, Alexander 1981', where='Book 3, p. 621'),
 dict(id='b3-kitchen-fire', book='b3', page=637, box=0, title='Fireplace in the hand-painted kitchen, Alexander 1986', where='Book 3, p. 623'),
 dict(id='b3-kitchen-mock', book='b3', page=638, box=0, title='Paper mock-up of the kitchen', where='Book 3, p. 624', said=[('greenish yellow', 50), ('green', 30), ('red', 10), ('turquoise-blue', 2)]),
 dict(id='b3-kitchen-2', book='b3', page=639, box=0, title='The painted kitchen, bench and wall', where='Book 3, p. 625'),
 dict(id='b3-kitchen-done', book='b3', page=640, box=0, title='The finished hand-painted kitchen', where='Book 3, p. 626'),
 dict(id='b3-sala', book='b3', page=644, box=0, title="Hand-painted children's bed alcoves, Sala house", where='Book 3, p. 630'),
 dict(id='b3-kaiser', book='b3', page=645, box=0, title='The blue of the Kaiser house', where='Book 3, p. 631'),
 dict(id='b3-hall', book='b3', page=649, box=0, title='Painted mock-up for the Eishin Great Hall', where='Book 3, p. 635'),
]

import csv
import decimal
from .models import Tax_Zeeslak, Bio_Zeeslak

def inladen_bio():
  with open('bio_.csv', 'rt') as bio_file:
      data = csv.reader(bio_file)
      next(data)
      for row in data:
          if row[6].endswith('jaar'):
              alleen_getal = row[6].removesuffix('jaar')
              getal_leeftijd = int(alleen_getal)
          else:
              getal_leeftijd = 8249

          if row[7].endswith('cm'):
              min_cm = row[7].removesuffix(' cm')
              float_lengte = float(min_cm)
              getal_lengte = decimal.Decimal(float_lengte)
          else:
              float_lengte = float(row[7])
              getal_lengte = decimal.Decimal(float_lengte)

          _, created = Bio_Zeeslak.objects.get_or_create(
              id=row[0],
              N_naam=row[1],
              woongebied=row[2],
              gps=row[3],
              ecosysteem=row[4],
              diepte=row[5],
              levensverwachting=getal_leeftijd,
              lengte_cm = getal_lengte,
              wetenschappelijke_beschrijving_uiterlijk=row[8],
              dieet = row[9],
              giftig=row[10].strip().lower() == "ja",
              verdediging=row[11],
              jaar_ontdekt=row[12],
              ontdekker=row[13],
          )
          _.save()


def inladen_tax():
    with open('tax_.csv','rt')as tax_file:
      data = csv.reader(tax_file)
      next(data)
      for row in data:
          bio_id = row[0]
          try:
              bio_obj = Bio_Zeeslak.objects.get(id=bio_id)
          except Bio_Zeeslak.DoesNotExist:
              bio_obj = None

          _, created = Tax_Zeeslak.objects.get_or_create(
              id=row[0],
              N_naam = row[1],
              E_naam = row[2],
              L_naam = row[3],
              stam = row[4],
              klasse = row[5],
              orde = row[6],
              familie = row[7],
              soort = row[8],
              link_bio = bio_obj
          )
          _.save()

from django.db import models
from .utils import split_plus_values, parse_gps_points, parse_depth_range

class Bio_Zeeslak(models.Model):
    id = models.AutoField(primary_key=True, serialize=True)
    N_naam = models.CharField(max_length=50)
    woongebied = models.CharField(max_length=50)
    gps = models.CharField(max_length=200)
    ecosysteem = models.CharField(max_length=50)
    diepte = models.CharField(max_length=50)
    levensverwachting = models.IntegerField()
    lengte_cm = models.DecimalField(max_digits=5, decimal_places=2)
    wetenschappelijke_beschrijving_uiterlijk = models.CharField(max_length=200)
    dieet = models.CharField(max_length=50)
    giftig = models.BooleanField()
    verdediging = models.CharField(max_length=100)
    jaar_ontdekt = models.IntegerField()
    ontdekker = models.CharField(max_length=50)
    depth_min = models.IntegerField(null=True)
    depth_max = models.IntegerField(null=True)

    lat1 = models.FloatField(null=True, blank=True)
    lon1 = models.FloatField(null=True, blank=True)
    lat2 = models.FloatField(null=True, blank=True)
    lon2 = models.FloatField(null=True, blank=True)

    def set_latlon_fields(self):
        coords = parse_gps_points(self.gps, max_points=3)

        for i in range(1, 4):
            setattr(self, f"lat{i}", None)
            setattr(self, f"lon{i}", None)

        for i, (lat, lon) in enumerate(coords, start=1):
            setattr(self, f"lat{i}", lat)
            setattr(self, f"lon{i}", lon)

    @property
    def depth_range(self):
        return parse_depth_range(self.diepte)

    def save(self, *args, **kwargs):
        self.set_latlon_fields()
        super().save(*args, **kwargs)

    def __str__(self):
        return str(self.id)

    class Meta:
        db_table = 'Bio_Zeeslak'
        verbose_name_plural = 'Bio_Zeeslakken'


class Tax_Zeeslak(models.Model):
    id = models.AutoField(primary_key=True, serialize=True)
    N_naam = models.CharField(max_length=50)
    E_naam = models.CharField(max_length=50)
    L_naam = models.CharField(max_length=50)
    stam = models.CharField(max_length=50)
    klasse = models.CharField(max_length=50)
    orde = models.CharField(max_length=50)
    familie = models.CharField(max_length=50)
    soort = models.CharField(max_length=50)
    link_bio = models.OneToOneField(Bio_Zeeslak, on_delete=models.CASCADE)

    orde1 = models.CharField(max_length=50, null=True, blank=True)
    orde2 = models.CharField(max_length=50, null=True, blank=True)
    orde3 = models.CharField(max_length=50, null=True, blank=True)

    def set_orde_fields(self):
        parts = split_plus_values(self.orde, max_items=3)

        self.orde1 = parts[0] if len(parts) > 0 else None
        self.orde2 = parts[1] if len(parts) > 1 else None
        self.orde3 = parts[2] if len(parts) > 2 else None

    def get_ordes_list(self):
        return [o for o in [self.orde1, self.orde2, self.orde3] if o]

    def to_location_dicts(self):
        if not self.link_bio:
            return []

        bio = self.link_bio
        depth_min, depth_max = bio.depth_range

        gps_points = [
            (bio.lat1, bio.lon1),
            (bio.lat2, bio.lon2),
        ]

        results = []
        for lat, lon in gps_points:
            if lat is None or lon is None:
                continue

            results.append({
                "id": self.id,
                "bio_id": bio.id,
                "lat": lat,
                "lon": lon,
                "name": self.N_naam,
                "species": self.soort,
                "stam": self.stam,
                "klasse": self.klasse,
                "orde": ", ".join(self.get_ordes_list()),
                "familie": self.familie,
                "depth_min": depth_min,
                "depth_max": depth_max,
                "habitat": bio.woongebied,
                "ecosystem": bio.ecosysteem,
                "diet": bio.dieet,
                "toxic": bio.giftig,
                "length_cm": float(bio.lengte_cm),
            })
        return results

    def save(self, *args, **kwargs):
        self.set_orde_fields()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.N_naam

    class Meta:
        db_table = 'Tax_Zeeslak'
        verbose_name_plural = 'Tax_Zeeslakken'

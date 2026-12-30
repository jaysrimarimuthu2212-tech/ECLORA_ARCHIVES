from django.core.management.base import BaseCommand
from explorer.models import SpaceIncident

# date|title|agency|category|description|achievement|wikipedia page
DATA = """
1957-10-04|Sputnik 1|Soviet Union|Satellite|The first artificial satellite placed in Earth orbit.|First satellite|Sputnik_1
1957-11-03|Sputnik 2 and Laika|Soviet Union|Satellite|Carried the dog Laika, who did not survive the flight.|First animal to orbit Earth|Sputnik_2
1958-02-01|Explorer 1|US Army|Satellite|First US satellite; its data led to finding the Van Allen radiation belt.|First US satellite|Explorer_1
1958-07-29|NASA established|NASA|Agency|The act creating NASA was signed; NASA began work on 1 October 1958.||NASA
1959-01-02|Luna 1|Soviet Union|Lunar|Missed the Moon and entered orbit around the Sun.|First spacecraft to reach the Moon's vicinity|Luna_1
1959-09-14|Luna 2|Soviet Union|Lunar|Deliberately hit the Moon.|First human-made object on the Moon|Luna_2
1959-10-07|Luna 3|Soviet Union|Lunar|Photographed the far side of the Moon.|First images of the far side|Luna_3
1961-04-12|Vostok 1 - Yuri Gagarin|Soviet Union|Human spaceflight|Gagarin completed one orbit of Earth.|First human in space|Vostok_1
1963-06-16|Vostok 6 - Tereshkova|Soviet Union|Human spaceflight|Valentina Tereshkova flew solo in orbit.|First woman in space|Vostok_6
1965-03-18|First spacewalk|Soviet Union|Human spaceflight|Alexei Leonov stepped outside Voskhod 2.|First spacewalk|Voskhod_2
1967-01-27|Apollo 1 fire|NASA|Accident|A cabin fire during a ground test killed three astronauts.||Apollo_1
1969-07-20|Apollo 11 Moon landing|NASA|Lunar|Armstrong and Aldrin landed while Collins orbited.|First humans on the Moon|Apollo_11
1970-04-11|Apollo 13|NASA|Failure|An oxygen tank exploded on the way to the Moon; the crew returned safely.||Apollo_13
1971-04-19|Salyut 1|Soviet Union|Space station|Launch of an orbiting laboratory.|First space station|Salyut_1
1975-04-19|Aryabhata|ISRO|Satellite|India's satellite, launched on a Soviet rocket.|First Indian satellite|Aryabhata_(satellite)
1977-08-20|Voyager 2|NASA|Deep space|Flew past Jupiter, Saturn, Uranus and Neptune.|Only probe to visit Uranus and Neptune|Voyager_2
1977-09-05|Voyager 1|NASA|Deep space|Studied Jupiter and Saturn, then travelled outward.|First probe in interstellar space|Voyager_1
1981-04-12|STS-1 Columbia|NASA|Human spaceflight|First orbital flight of the Space Shuttle.|First Space Shuttle flight|STS-1
1986-01-28|Challenger disaster|NASA|Accident|An O-ring seal failed after launch; seven crew died.||Space_Shuttle_Challenger_disaster
1986-02-20|Mir space station|Soviet Union|Space station|First module of a modular station launched.|First modular space station|Mir
1990-04-24|Hubble Space Telescope|NASA and ESA|Telescope|Observatory launched to low Earth orbit.|Decades of deep space images|Hubble_Space_Telescope
1995-10-06|51 Pegasi b exoplanet|Geneva Observatory|Discovery|Mayor and Queloz announced a planet around a Sun-like star.|First exoplanet found around a Sun-like star|51_Pegasi_b
1997-07-04|Mars Pathfinder|NASA|Mars|Landed with the Sojourner rover.|First Mars rover|Mars_Pathfinder
1998-11-20|International Space Station|International|Space station|The first module, Zarya, was launched.|Long-term international laboratory|International_Space_Station
2003-02-01|Columbia disaster|NASA|Accident|Wing damage led to break-up on re-entry; seven crew died.||Space_Shuttle_Columbia_disaster
2003-10-15|Shenzhou 5|CNSA|Human spaceflight|Yang Liwei orbited Earth.|First Chinese crewed spaceflight|Shenzhou_5
2008-10-22|Chandrayaan-1|ISRO|Lunar|Lunar orbiter whose instruments helped find water molecules.|India's first lunar mission|Chandrayaan-1
2014-09-24|Mangalyaan|ISRO|Mars|Mars Orbiter Mission entered Mars orbit.|India's first Mars orbiter|Mars_Orbiter_Mission
2015-09-14|Gravitational waves|LIGO|Discovery|Signal from two merging black holes; announced in 2016.|First direct detection|First_observation_of_gravitational_waves
2018-08-12|Parker Solar Probe|NASA|Deep space|Probe sent to study the Sun's corona.|Closest approach to the Sun by a spacecraft|Parker_Solar_Probe
2019-01-03|Chang'e 4|CNSA|Lunar|Lander and rover on the Moon's far side.|First far side soft landing|Chang%27e_4
2019-04-10|Black hole image|Event Horizon Telescope|Discovery|Image of the black hole in galaxy M87 released.|First image of a black hole shadow|Event_Horizon_Telescope
2021-12-25|James Webb Space Telescope|NASA, ESA and CSA|Telescope|Infrared observatory launched.|Views of very distant galaxies|James_Webb_Space_Telescope
2023-08-23|Chandrayaan-3|ISRO|Lunar|Soft landing near the Moon's south polar region.|First landing near the lunar south pole|Chandrayaan-3
"""

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        for line in DATA.strip().splitlines():
            d, t, a, c, desc, ach, page = line.split("|")
            SpaceIncident.objects.update_or_create(title=t, defaults=dict(date=d, agency=a, category=c, description=desc, achievement=ach, source_title="Wikipedia: " + t, source_url="https://en.wikipedia.org/wiki/" + page))
        self.stdout.write(f"{SpaceIncident.objects.count()} events ready")

# -*- coding: utf-8 -*-

#  python-holidays
#  ---------------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Author:  ryanss <ryanssdev@icloud.com> (c) 2014-2017
#           dr-prodigy <maurizio.montel@gmail.com> (c) 2017-2020
#  Website: https://github.com/dr-prodigy/python-holidays
#  License: MIT (see LICENSE file)

from datetime import date

from dateutil.easter import easter
from dateutil.relativedelta import relativedelta as rd
from holidays.constants import FRI, SAT
from holidays.constants import JAN, APR, MAY, JUN, JUL, OCT
from holidays.holiday_base import HolidayBase
from holidays.utils import get_gre_date

WEEKEND = (FRI, SAT)


class Egypt(HolidayBase):

    def __init__(self, **kwargs):
        """TODO: Implement this function"""
        self.country = "EG"
        self.weekend = WEEKEND
        HolidayBase.__init__(self, **kwargs)

    def _populate(self, year):
        """
        # Function to store the holiday name in the appropriate
        # date and to shift the Public holiday in case it happens
        # on a Saturday(Weekend)
        # (NOT USED)
        def is_weekend(self, hol_date, hol_name):
            if hol_date.weekday() == FRI:
                self[hol_date] = hol_name + " [Friday]"
                self[hol_date + rd(days=+2)] = "Sunday following " + hol_name
            else:
                self[hol_date] = hol_name
        """
        """TODO: Implement this function"""
        
        # Fixed Gregorian holidays
        self[date(year, JAN, 1)] = "New Year's Day"
        self[date(year, JAN, 25)] = "Revolution Day"
        self[date(year, APR, 25)] = "Sinai Liberation Day" 
        self[date(year, MAY, 1)] = "Labour Day"
        self[date(year, JUL, 23)] = "Revolution Day"
        
        # Easter (Coptic Orthodox)
        easter_date = easter(year, method=2)  # Orthodox Easter
        self[easter_date] = "Orthodox Easter"
        
        # Islamic holidays (these dates move each year)
        # Islamic New Year
        for hijri_year in range(1400, 1500):  # Cover reasonable range
            islamic_new_year = get_gre_date(hijri_year, 1, 1)
            if islamic_new_year and islamic_new_year.year == year:
                self[islamic_new_year] = "Islamic New Year"
        
        # Prophet's Birthday (12th Rabi' al-awwal)
        for hijri_year in range(1400, 1500):
            prophets_birthday = get_gre_date(hijri_year, 3, 12)
            if prophets_birthday and prophets_birthday.year == year:
                self[prophets_birthday] = "Prophet's Birthday"
        
        # Eid al-Fitr (1st Shawwal)
        for hijri_year in range(1400, 1500):
            eid_fitr = get_gre_date(hijri_year, 10, 1)
            if eid_fitr and eid_fitr.year == year:
                self[eid_fitr] = "Eid al-Fitr"
                # Usually celebrated for 3 days
                self[eid_fitr + rd(days=1)] = "Eid al-Fitr Holiday"
                self[eid_fitr + rd(days=2)] = "Eid al-Fitr Holiday"
        
        # Eid al-Adha (10th Dhu al-Hijjah)  
        for hijri_year in range(1400, 1500):
            eid_adha = get_gre_date(hijri_year, 12, 10)
            if eid_adha and eid_adha.year == year:
                self[eid_adha] = "Eid al-Adha"
                # Usually celebrated for 4 days
                self[eid_adha + rd(days=1)] = "Eid al-Adha Holiday"
                self[eid_adha + rd(days=2)] = "Eid al-Adha Holiday"
                self[eid_adha + rd(days=3)] = "Eid al-Adha Holiday"


class EG(Egypt):
    pass


class EGY(Egypt):
    pass

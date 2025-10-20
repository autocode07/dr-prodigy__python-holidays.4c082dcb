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

from holidays.constants import JAN, MAY, DEC
from holidays.constants import MON, THU, FRI, SUN
from holidays.holiday_base import HolidayBase


class Norway(HolidayBase):
    """
    Norwegian holidays.
    Note that holidays falling on a sunday is "lost",
    it will not be moved to another day to make up for the collision.

    In Norway, ALL sundays are considered a holiday (https://snl.no/helligdag).
    Initialize this class with include_sundays=False
    to not include sundays as a holiday.

    Primary sources:
    https://lovdata.no/dokument/NL/lov/1947-04-26-1
    https://no.wikipedia.org/wiki/Helligdager_i_Norge
    https://www.timeanddate.no/merkedag/norge/
    """

    def __init__(self, include_sundays=True, **kwargs):
        """

        :param include_sundays: Whether to consider sundays as a holiday
        (which they are in Norway)
        :param kwargs:
        """
        self.include_sundays = include_sundays
        super(Norway, self).__init__(**kwargs)

    def _populate(self, year):
        # New Year's Day
        self[date(year, JAN, 1)] = "Første nyttårsdag"
        
        # Easter-based holidays
        easter_date = easter(year)
        
        # Maundy Thursday (Thursday before Easter)
        self[easter_date + rd(days=-3)] = "Skjærtorsdag"
        
        # Good Friday (Friday before Easter)
        self[easter_date + rd(days=-2)] = "Langfredag"
        
        # Easter Sunday
        self[easter_date] = "Første påskedag"
        
        # Easter Monday
        self[easter_date + rd(days=1)] = "Andre påskedag"
        
        # Ascension Day (39 days after Easter)
        self[easter_date + rd(days=39)] = "Kristi himmelfartsdag"
        
        # Whit Sunday (49 days after Easter)
        self[easter_date + rd(days=49)] = "Første pinsedag"
        
        # Whit Monday (50 days after Easter)
        self[easter_date + rd(days=50)] = "Andre pinsedag"
        
        # Labour Day
        self[date(year, MAY, 1)] = "Første mai"
        
        # Constitution Day
        self[date(year, MAY, 17)] = "Grunnlovsdag"
        
        # Christmas Day
        self[date(year, DEC, 25)] = "Første juledag"
        
        # Boxing Day
        self[date(year, DEC, 26)] = "Andre juledag"
        
        # Add all Sundays if include_sundays is True
        if self.include_sundays:
            d = date(year, JAN, 1)
            while d.year == year:
                if d.weekday() == SUN:
                    self[d] = "Søndag"
                d += rd(days=1)


class NO(Norway):
    pass


class NOR(Norway):
    pass

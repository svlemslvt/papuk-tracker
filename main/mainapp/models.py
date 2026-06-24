from django.db import models
from django.contrib.auth.models import User

class Item(models.Model):
    name = models.CharField('предмет', max_length=35)

    def __str__(self):
        return self.name


class Match(models.Model):
    match_id = models.TextField('Айди Матча')

    radiantplayer_1 = models.JSONField("статистика игрока 1")
    radiantplayer_2 = models.JSONField("статистика игрока 2")
    radiantplayer_3 = models.JSONField("статистика игрока 3")
    radiantplayer_4 = models.JSONField("статистика игрока 4")
    radiantplayer_5 = models.JSONField("статистика игрока 5")

    direplayer_1 = models.JSONField('статистика игрока 1')
    direplayer_2 = models.JSONField('статистика игрока 2')
    direplayer_3 = models.JSONField('статистика игрока 3')
    direplayer_4 = models.JSONField('статистика игрока 4')
    direplayer_5 = models.JSONField('статистика игрока 5')

    radiantplayer_items_1 = models.ManyToManyField(Item, related_name='radiant_items_1')
    radiantplayer_items_2 = models.ManyToManyField(Item, related_name='radiant_items_2')
    radiantplayer_items_3 = models.ManyToManyField(Item, related_name='radiant_items_3')
    radiantplayer_items_4 = models.ManyToManyField(Item, related_name='radiant_items_4')
    radiantplayer_items_5 = models.ManyToManyField(Item, related_name='radiant_items_5')

    direplayer_items_1 = models.ManyToManyField(Item, related_name='dire_items_1')
    direplayer_items_2 = models.ManyToManyField(Item, related_name='dire_items_2')
    direplayer_items_3 = models.ManyToManyField(Item, related_name='dire_items_3')
    direplayer_items_4 = models.ManyToManyField(Item, related_name='dire_items_4')
    direplayer_items_5 = models.ManyToManyField(Item, related_name='dire_items_5')
    
    direplayer_user_1 = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='dire_users_1')
    direplayer_user_2 = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='dire_users_2')
    direplayer_user_3 = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='dire_users_3')
    direplayer_user_4 = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='dire_users_4')
    direplayer_user_5 = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='dire_users_5')


    def __str__(self):
        return self.match_id



    class Meta:
        verbose_name = 'Match'
        verbose_name_plural = 'Matches'

class Profile(models.Model):
    owner = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    stats = models.JSONField('Статистика', default={})
    matches = models.ManyToManyField(Match)


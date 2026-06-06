from django.db import models


class Deviceinfo(models.Model):
    deviceid = models.CharField(db_column='deviceId', primary_key=True, max_length=20)
    devicename = models.CharField(db_column='deviceName', max_length=20)
    offset = models.FloatField()
    loweroutlier = models.FloatField(db_column='lowerOutlier')
    upperoutlier = models.FloatField(db_column='upperOutlier')

    class Meta:
        db_table = 'deviceInfo'


class Supervisorinfo(models.Model):
    supervisorid = models.CharField(db_column='supervisorId', primary_key=True, max_length=20)
    supervisorname = models.CharField(db_column='supervisorName', max_length=20)
    supervisormail = models.CharField(db_column='supervisorMail', max_length=100)
    supervisorphone = models.CharField(db_column='supervisorPhone', max_length=100)

    class Meta:
        db_table = 'supervisorInfo'


class Abnormaldata(models.Model):
    recordtime = models.DateTimeField(db_column='recordTime', primary_key=True)
    data = models.FloatField()
    direction = models.CharField(max_length=10)
    deviceid = models.ForeignKey(Deviceinfo, models.DO_NOTHING, db_column='deviceId')

    class Meta:
        db_table = 'abnormalData'
        unique_together = (('recordtime', 'direction', 'deviceid'),)


class Earthquakeinfo(models.Model):
    earthquakeid = models.CharField(db_column='earthquakeId', primary_key=True, max_length=20)
    level = models.FloatField()
    starttime = models.DateField(db_column='startTime')
    longitude = models.FloatField()
    latitude = models.FloatField()
    depth = models.FloatField()
    location = models.CharField(max_length=100)

    class Meta:
        db_table = 'earthquakeInfo'


class Historicaldata(models.Model):
    time = models.DateTimeField(primary_key=True)
    xdata = models.FloatField(db_column='xData')
    ydata = models.FloatField(db_column='yData')
    zdata = models.FloatField(db_column='zData')
    deviceid = models.ForeignKey(Deviceinfo, models.DO_NOTHING, db_column='deviceId')

    class Meta:
        db_table = 'historicalData'
        unique_together = (('time', 'deviceid'),)


class Seismicdata(models.Model):
    recordtime = models.DateField(db_column='recordTime', primary_key=True)
    xdata = models.FloatField(db_column='xData')
    ydata = models.FloatField(db_column='yData')
    zdata = models.FloatField(db_column='zData')
    deviceid = models.ForeignKey(Deviceinfo, models.DO_NOTHING, db_column='deviceId')
    earthquakeid = models.ForeignKey(Earthquakeinfo, models.DO_NOTHING, db_column='earthquakeId')

    class Meta:
        db_table = 'seismicData'


class Warning(models.Model):
    id = models.CharField(primary_key=True, max_length=20)
    deviceid = models.CharField(db_column='deviceId', max_length=20, blank=True, null=True)
    push_time = models.DateTimeField(blank=True, null=True)
    level = models.CharField(max_length=10, blank=True, null=True)
    emails = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'warning'

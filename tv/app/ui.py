#!/usr/bin/python3
import sys,os,time,math,shutil,json,subprocess as sp,threading,signal,re,ipaddress
from pathlib import Path
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
import eve,audio_route,app_windows
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
PREVIEW='--preview' in sys.argv
HOME=Path.home()/'.local/state/eve-tv'
WALL=['Орбита','Дюны','Эхо','Слои','Графит']
def btIcon():
    pix=QPixmap(64,64);pix.fill(Qt.GlobalColor.transparent)
    p=QPainter(pix);p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setPen(QPen(QColor('#f6f7ff'),5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap,Qt.PenJoinStyle.RoundJoin))
    p.drawPolyline(QPolygonF([QPointF(x,y) for x,y in [(15,17),(46,46),(31,59),(31,5),(46,18),(15,47)]]))
    p.end();return QIcon(pix)
def outputs():
    if PREVIEW:return [('alsa_output.hdmi','HDMI · Телевизор'),('bluez_sink.demo','Bluetooth · Колонка')]
    try:
        return [(key,val[0]) for key,val in audio_route.choices().items()]
    except Exception:return []
def route_audio(sink):
    if not PREVIEW:audio_route.route(sink)
def cmd(*args):
    try:return eve.run(*args).strip()
    except Exception:return ''
def lan():
    ips=[]
    for line in cmd('ip','-4','-o','addr','show','scope','global').splitlines():
        p=line.split()
        if len(p)>3 and p[1].startswith(('wl','en','eth','zt')):
            ip=p[3].split('/')[0]
            if ipaddress.ip_address(ip).is_private:ips.append((p[1].startswith('zt'),ip))
    return ','.join(i for _,i in sorted(ips))
def displays():
    status=cmd('xrandr','--query')
    outputs=re.findall(r'^(\S+) connected',status,re.M)
    active=re.findall(r'^(\S+) connected (?:primary )?\d+x\d+',status,re.M)
    external=next((x for x in outputs if x.startswith(('HDMI','DP-'))),None)
    if external and (external not in active or len(active)>1):
        try:
            eve.run('xrandr','--output',external,'--auto','--primary')
            if re.search('^'+re.escape(external)+r' connected (?:primary )?\d+x',cmd('xrandr'),re.M):
                for out in active:
                    if out.startswith(('eDP','LVDS')):cmd('xrandr','--output',out,'--off')
        except Exception:pass
    if not external and not active and outputs:cmd('xrandr','--output',outputs[0],'--auto')
    return external
def bg(p,rect,k):
    p.save();p.setClipRect(rect);p.translate(rect.topLeft());p.scale(rect.width()/1600,rect.height()/900)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.fillRect(0,0,1600,900,QColor(['#101114','#121313','#101015','#121216','#101011'][k]))
    p.setPen(Qt.PenStyle.NoPen)
    if k==0:
        p.fillRect(0,0,1600,900,QColor('#090e1f'))
        for x,y,r,c in [(1240,10,940,'#3342a4'),(1600,500,700,'#462361'),(320,840,580,'#102d48')]:
            g=QRadialGradient(x,y,r);g.setColorAt(0,QColor(c));g.setColorAt(1,QColor(0,0,0,0));p.fillRect(0,0,1600,900,g)
        p.setBrush(Qt.BrushStyle.NoBrush)
        for i in range(34):
            p.setPen(QPen(QColor(160,198,255,42-i),1.2))
            p.drawEllipse(QPointF(1290+i*5,-375+i*3),520+i*8,525+i*8)
    elif k==1:
        for i in range(10):
            a=QPainterPath();a.moveTo(0,900)
            for x in range(0,1605,4):a.lineTo(x,264+i*71+99*math.cos(x/282+i*.24)+44*math.sin(x/135))
            a.lineTo(1600,900);a.closeSubpath()
            p.fillPath(a,QColor(46-i*3,45-i*3,42-i*3))
    elif k==2:
        for i in range(85):
            p.setPen(QPen(QColor(160,166,200,40),1.6))
            a=QPainterPath(QPointF(-5,300+6*i));a.cubicTo(530,-350+i*14,900,1170-i*14,1610,281+i*6);p.drawPath(a)
    elif k==3:
        p.translate(730,400);p.rotate(-38)
        for i in range(12):
            p.setBrush(QColor(25+i,26+i,30+i))
            p.drawRoundedRect(QRectF(-940+160*i,-1100+(i%3)*155,155,1850),77,77)
    p.restore()
class Tile(QPushButton):
    def __init__(self,title,img,sub,fn):
        super().__init__();self.title=title;self.sub=sub;self.img=QPixmap(img) if img else None
        self.setAccessibleName(title);self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Expanding)
        self.clicked.connect(fn);self.a=QVariantAnimation(self);self.a.setDuration(190)
        self.level=0.;self.a.valueChanged.connect(self.change)
    def change(self,v):self.level=v;self.update()
    def anim(self):
        self.a.stop();self.a.setStartValue(self.level);self.a.setEndValue(1. if self.hasFocus() or self.underMouse() else 0.);self.a.start()
    def enterEvent(self,e):super().enterEvent(e);self.anim()
    def leaveEvent(self,e):super().leaveEvent(e);self.anim()
    def focusInEvent(self,e):super().focusInEvent(e);self.anim()
    def focusOutEvent(self,e):super().focusOutEvent(e);self.anim()
    def paintEvent(self,e):
        p=QPainter(self);p.setRenderHint(QPainter.RenderHint.Antialiasing);p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        w,h=self.width(),self.height();u=min(w/420,h/206)
        m=(10-5*self.level+(4 if self.isDown() else 0))*u
        c={'YouTube':'#ff203f','SoundCloud':'#ff6a15','Twitch':'#a66cff','Brave':'#ff9251','Prizrak-Box':'#4fc8da','Настройки':'#77a4ff'}[self.title]
        rect=QRectF(m,m,w-2*m,h-2*m)
        p.setPen(QPen(QColor(255,255,255,int(35+210*self.level)),(1+2*self.level)*u))
        grad=QLinearGradient(0,h,w,0);grad.setColorAt(0,QColor('#161d33'));grad.setColorAt(1,QColor(c).darker(int(280-105*self.level)))
        p.setBrush(grad);p.drawRoundedRect(rect,26*u,26*u)
        p.save();p.setClipPath(self.clip(rect,26*u));p.setPen(Qt.PenStyle.NoPen)
        g=QRadialGradient(w*.84,h*.45,h*.89);cc=QColor(c);cc.setAlpha(110);g.setColorAt(0,cc);g.setColorAt(1,QColor(0,0,0,0));p.fillRect(rect,g)
        side=int((97+self.level*9)*u);x=int(w-side-38*u);y=int((h-side)/2)
        if self.img:
            if self.title=='YouTube':p.fillRect(x+side//4,y+side//4,side//2,side//2,QColor('white'))
            p.drawPixmap(x,y,side,side,self.img)
        p.restore()
        font=QFont('DejaVu Sans');font.setPixelSize(max(13,int(30*u)));font.setBold(True);p.setFont(font);p.setPen(QColor('white'))
        p.drawText(int(34*u),int(h*.53),self.title)
        font.setBold(False);font.setPixelSize(max(10,int(17*u)));p.setFont(font);p.setPen(QColor('#ccd4ef'));p.drawText(int(34*u),int(h*.70),self.sub)
    def clip(self,r,k):
        path=QPainterPath();path.addRoundedRect(r,k,k);return path
class Intro(QWidget):
    def __init__(self,parent,reverse,done):
        super().__init__(parent);self.setGeometry(parent.rect());parent.installEventFilter(self);self.pic=QPixmap('icon.png');self.t=0.;self.rev=reverse
        self.anim=QVariantAnimation(self);self.anim.setDuration(960 if reverse else 1450);self.anim.setStartValue(0.);self.anim.setEndValue(1.)
        self.anim.valueChanged.connect(self.frame);self.anim.finished.connect(self.deleteLater);self.anim.finished.connect(done)
        self.show();self.raise_();self.anim.start()
    def eventFilter(self,obj,event):
        if event.type() in (QEvent.Type.Resize,QEvent.Type.Show) and obj is self.parentWidget():
            self.setGeometry(obj.rect())
            self.raise_()
        return False
    def frame(self,t):self.t=t;self.update()
    def paintEvent(self,e):
        p=QPainter(self);p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        a=self.t;t=1-a if self.rev else a
        p.setOpacity(min(1,(1-t)*5));p.fillRect(self.rect(),QColor('#080e22'))
        w,h=self.width(),self.height();g=QRadialGradient(w*.5,h*.48,h*(.12+t*.9));g.setColorAt(0,QColor('#4159b6'));g.setColorAt(1,QColor('#080e22'));p.fillRect(self.rect(),g)
        k=1-(1-min(1,t*1.65))**4;size=int(h*(.08+.13*k+.02*t))
        p.setOpacity(min(k,(1-t)*5));p.drawPixmap((w-size)//2,int(h*.45-size/2),size,size,self.pic)
        f=QFont('DejaVu Sans');f.setPixelSize(int(h*.045));f.setBold(True);p.setFont(f);p.setPen(QColor('white'));p.drawText(QRectF(0,h*.59,w,h*.09),Qt.AlignmentFlag.AlignCenter,'EVE TV')
class Screen(QWidget):
    eventBus=pyqtSignal(str,object)
    def __init__(self):
        super().__init__()
        self.setWindowTitle('EVE TV');self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.cfg=QSettings('eve','TV');self.wall=0 if PREVIEW else int(self.cfg.value('wall',0))%5
        self.pin='';self.ip='';self.external=None;self.busy=False;self.stats=None
        self.eventBus.connect(self.updateStats)
        if not PREVIEW:
            app.screenAdded.connect(lambda *_:QTimer.singleShot(900,self.replug))
            app.screenRemoved.connect(lambda *_:QTimer.singleShot(900,self.replug))
        self.resize(1440,810);self.layout1=QVBoxLayout(self);self.layout1.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
        top=QHBoxLayout();self.layout1.addLayout(top)
        logo=QLabel();logo.setPixmap(QPixmap('icon.png').scaledToHeight(46,Qt.TransformationMode.SmoothTransformation));top.addWidget(logo)
        top.addWidget(QLabel('<b style="font-size:30px">EVE</b> <b style="font-size:18px">TV</b>'));top.addStretch()
        self.speed=QLabel('↓  —   ↑  —  ');top.addWidget(self.speed)
        self.bt=self.btn('Bluetooth',self.bluetooth);self.bt.setIcon(btIcon());self.bt.setIconSize(QSize(21,21));top.addWidget(self.bt)
        self.lastSink='';self.preferred=self.cfg.value('speaker','')
        self.vpn=self.btn('VPN  ·  —',lambda:self.launch('prizrak'));top.addWidget(self.vpn)
        self.wifi=self.btn('Wi-Fi',self.network);top.addWidget(self.wifi)
        self.clock=QLabel();top.addSpacing(14);top.addWidget(self.clock)
        self.layout1.addStretch(3)
        self.date=QLabel();self.layout1.addWidget(self.date)
        self.title=QLabel('Главная');self.title.setObjectName('title');self.layout1.addWidget(self.title)
        self.row=QGridLayout();self.row.setSpacing(0);self.layout1.addLayout(self.row)
        self.tiles=[Tile('YouTube','youtube.png','Видео',lambda:self.launch('youtube')),Tile('SoundCloud','soundcloud.png','Музыка',lambda:self.launch('soundcloud')),Tile('Twitch','twitch.png','Трансляции',lambda:self.launch('twitch')),Tile('Brave','brave.png','Браузер',lambda:self.launch('brave')),Tile('Prizrak-Box','prizrak.png','VPN',lambda:self.launch('prizrak')),Tile('Настройки','settings.png','Система и медиа',self.settings)]
        for i,t in enumerate(self.tiles):self.row.addWidget(t,i//3,i%3)
        self.layout1.addStretch(3)
        foot=QHBoxLayout();self.layout1.addLayout(foot)
        self.pair=self.btn('Пульт  ·  Подключить',self.pairing);foot.addWidget(self.pair);foot.addSpacing(12);foot.addWidget(self.btn('Окна',self.switcher));foot.addStretch()
        self.note=QLabel('');foot.addWidget(self.note);foot.addSpacing(14);foot.addWidget(self.btn('Питание',self.power))
        self.tiles[0].setFocus()
        self.timer=QTimer(self);self.timer.timeout.connect(self.tick);self.timer.start(2500)
        self.tick()
    def replug(self):
        displays()
        self.showFullScreen()
    def resizeEvent(self,e):
        w,h=self.width(),self.height()
        self.bt.setText('Bluetooth' if w>=1080 else '')
        self.bt.setAccessibleName('Bluetooth и звук')
        self.speed.setVisible(w>=1200);self.note.setVisible(w>=1040);self.vpn.setVisible(w>=980)
        self.layout1.setContentsMargins(int(w*.064),int(h*.06),int(w*.064),int(h*.06))
        self.layout1.setSpacing(0)
        self.date.setContentsMargins(int(w*.005),0,0,max(8,int(h*.016)))
        self.title.setContentsMargins(int(w*.005),0,0,max(16,int(h*.032)))
        self.row.setHorizontalSpacing(max(10,int(w*.012)))
        self.row.setVerticalSpacing(max(8,int(h*.018)))
        for t in self.tiles:t.setFixedHeight(int(min(h*.212,w*.139)))
        s=max(12,min(23,int(w/89)))
        self.setStyleSheet('QWidget{color:#f4f4f6;font-family:"DejaVu Sans";font-size:%dpx} QLabel#title{font-weight:bold;font-size:%dpx} QDialog,QMessageBox,QInputDialog{background:#17171b} QPushButton,QLineEdit,QComboBox{background:rgba(255,255,255,16);border:1px solid #494950;border-radius:15px;padding:10px 14px} QPushButton:focus,QPushButton:hover{background:#39393e;border:1px solid white} QAbstractItemView{background:#202024;color:white}'%(s,2*s))
    def paintEvent(self,e):
        p=QPainter(self);bg(p,self.rect(),self.wall)
    def btn(self,t,f):
        v=QPushButton(t);v.setCursor(Qt.CursorShape.PointingHandCursor);v.clicked.connect(lambda _:f());return v
    def keyPressEvent(self,e):
        k=e.key()
        if k==Qt.Key.Key_Escape:self.close()
        elif k in (Qt.Key.Key_Left,Qt.Key.Key_Right,Qt.Key.Key_Up,Qt.Key.Key_Down):
            i=next((n for n,t in enumerate(self.tiles) if t.hasFocus()),0)
            self.tiles[(i+(3 if k in (Qt.Key.Key_Up,Qt.Key.Key_Down) else 1 if k==Qt.Key.Key_Right else -1))%6].setFocus()
        elif k in (Qt.Key.Key_Enter,Qt.Key.Key_Return) and isinstance(self.focusWidget(),QPushButton):self.focusWidget().click()
        elif k==Qt.Key.Key_F2:self.settings()
        elif k==Qt.Key.Key_F3:self.pairing()
        else:super().keyPressEvent(e)
    def closeEvent(self,e):
        self.timer.stop();e.accept();app.quit()
    def dialog(self,t):
        d=QDialog(self);d.setWindowTitle(t);d.setMinimumWidth(min(self.width()-40,690));d.setStyleSheet("QDialog{background:#12192c} QWidget{font-size:%dpx} QPushButton{padding:7px 12px;border-radius:10px}"%max(12,min(18,self.height()//50)))
        v=QVBoxLayout(d);v.setContentsMargins(25,22,25,22);v.setSpacing(12)
        head=QHBoxLayout();head.addWidget(QLabel('<b>'+t+'</b>'));head.addStretch();head.addWidget(self.btn('Закрыть',d.reject));v.addLayout(head)
        return d,v
    def tell(self,t):QMessageBox.information(self,'EVE TV',t)
    def switcher(self):
        d,v=self.dialog('Открытые окна')
        listing=QListWidget()
        listing.setStyleSheet('QListWidget{background:#12192c;border:0} QListWidget::item{padding:12px;border-radius:8px} QListWidget::item:selected{background:#254565;color:white}')
        listing.setFixedHeight(min(420,self.height()-200))
        v.addWidget(listing)
        for key,wid in app_windows.clients():
            title=cmd('xdotool','getwindowname',wid)
            item=QListWidgetItem(title or key)
            item.setData(Qt.ItemDataRole.UserRole,(key,wid))
            listing.addItem(item)
        if not listing.count():
            d.deleteLater();return self.tell('Нет открытых приложений.')
        def choose(item):
            key,wid=item.data(Qt.ItemDataRole.UserRole)
            if (key,wid) in app_windows.clients():
                d.accept()
                QTimer.singleShot(100,lambda:cmd('xdotool','windowactivate',wid))
        listing.setCurrentRow(0);listing.setFocus()
        listing.itemClicked.connect(choose)
        listing.itemActivated.connect(choose)
        d.exec();d.deleteLater()
    def power(self):
        d,v=self.dialog('Питание')
        def ask(label,op):
            if QMessageBox.question(d,label,'Закрыть приложения и продолжить?')!=QMessageBox.StandardButton.Yes:return
            d.accept()
            self.motion(True,lambda:sp.Popen(['xfce4-session-logout',op]))
        for label,op in [('Выключить','--halt'),('Перезагрузить','--reboot')]:
            v.addWidget(self.btn(label,lambda l=label,o=op:ask(l,o)))
        v.addWidget(self.btn('На рабочий стол',self.close));d.exec()
    def motion(self,rev,done):
        if self.cfg.value('motion',True,type=bool):self.intro=Intro(self,rev,done)
        else:done()
    def launch(self,key):

        executable=app_windows.APPS.get(key,'brave-browser')
        if not PREVIEW and shutil.which(executable):app_windows.request(key)
        else:self.tell('Приложение ещё не установлено. Проверьте интернет и статус обновлений.')
    def settings(self):
        if QApplication.activeModalWidget():return
        d,v=self.dialog('Настройки');grid=QGridLayout();v.addLayout(grid);i=0
        for t,fn in [('Экран и звук',self.display),('Медиаплеер  ·  Parole',lambda:self.launch('player')),('Файлы  ·  Thunar',lambda:self.launch('files')),('Громкость и выходы',lambda:self.launch('sound')),('Wi-Fi  ·  подключиться',self.network),('Пульт Android',self.pairing),('Обои  ·  '+WALL[self.wall],self.wallpapers),('VPN  ·  открыть Prizrak-Box',lambda:self.launch('prizrak')),('Рабочий стол Debian  ·  Esc',self.close)]:
            grid.addWidget(self.btn(t,fn),i//2,i%2);i+=1
        box=QCheckBox('Анимация при запуске и выключении');box.setChecked(self.cfg.value('motion',True,type=bool));box.toggled.connect(lambda x:self.cfg.setValue('motion',x));v.addWidget(box)
        d.exec()
    def wallpapers(self):
        d,v=self.dialog('Обои')
        for i,name in enumerate(WALL):
            pix=QPixmap(130,56);p=QPainter(pix);bg(p,pix.rect(),i);p.end()
            def select(n=i):
                self.wall=n;self.update();d.accept()
                if not PREVIEW:self.cfg.setValue('wall',n)
            b=self.btn('   '+name,select);b.setIcon(QIcon(pix));b.setIconSize(pix.size());v.addWidget(b)
        d.exec()
    def pairing(self):
        if QApplication.activeModalWidget():return
        d,v=self.dialog('Пульт Android')
        info=QLabel('После сопряжения с приставкой нажмите «Подключиться к ТВ» в пульте и введите код с этого экрана.');info.setWordWrap(True);v.addWidget(info)
        code=QLabel();code.setAlignment(Qt.AlignmentFlag.AlignCenter);code.setStyleSheet('font-size:30px;font-weight:bold;color:#a8e8ff;padding:10px');v.addWidget(code)
        mark=QLabel();mark.setAlignment(Qt.AlignmentFlag.AlignCenter);v.addWidget(mark)
        def refresh():
            text=self.pin.splitlines()
            code.setText(text[-1] if text and len(text[-1])<28 else 'Ожидание…')
            mark.setText(text[0] if len(text)>1 else '')
        refresh();timer=QTimer(d);timer.timeout.connect(refresh);timer.start(1000)
        status=QLabel();status.setWordWrap(True);v.addWidget(status)
        def pairbt():
            try:
                import dbus
                bus=dbus.SystemBus()
                props=dbus.Interface(bus.get_object('org.bluez','/org/bluez/hci0'),'org.freedesktop.DBus.Properties')
                def put(k,x):props.Set('org.bluez.Adapter1',k,x)
                put('Powered',dbus.Boolean(True))
                put('PairableTimeout',dbus.UInt32(120))
                put('DiscoverableTimeout',dbus.UInt32(120))
                put('Pairable',dbus.Boolean(True))
                put('Discoverable',dbus.Boolean(True))
                status.setText('Видимость включена на 2 минуты. Сверьте цифры на обоих экранах.')
                QTimer.singleShot(120000,status.clear)
            except Exception:status.setText('Не удалось включить видимость. Откройте настройки Bluetooth.')
        v.addWidget(self.btn('Включить видимость Bluetooth на 2 минуты',pairbt))
        def reset():
            if not PREVIEW and QMessageBox.question(d,'Новый код','Сбросить привязку текущего телефона?')==QMessageBox.StandardButton.Yes:
                eve.run('systemctl','--user','stop','eve-receiver')
                (HOME/'token').unlink(missing_ok=True)
                (HOME/'pairing').unlink(missing_ok=True)
                eve.run('systemctl','--user','start','eve-receiver')
                self.remote()
        v.addWidget(self.btn('Новый код и сброс привязки',reset));d.exec();timer.stop()
    def audioPicker(self,v,applied=None):
        v.addWidget(QLabel('Вывод звука'))
        box=QComboBox();row=QHBoxLayout();row.addWidget(box,1);v.addLayout(row)
        def reload():
            box.clear();current=cmd('pactl','get-default-sink') if not PREVIEW else 'bluez_sink.demo'
            for key,desc in outputs():
                box.addItem(desc,key)
                if key==current:box.setCurrentIndex(box.count()-1)
        def select():
            key=box.currentData()
            if not key:return self.tell('Выход не найден. Обновите список.')
            try:
                with audio_route.lock:
                    route_audio(key)
                    self.preferred=key;self.lastSink=key
            except Exception:return self.tell('Не удалось переключить звук.')
            if not PREVIEW:self.cfg.setValue('speaker',key);self.cfg.sync()
            reload()
            if applied:applied()
        reload()
        row.addWidget(self.btn('Обновить',reload));row.addWidget(self.btn('Выбрать',select))
    def display(self):
        try:b=eve.Backend()
        except Exception:return self.tell('Нет активного экрана или аудиовыхода.')
        d,v=self.dialog('Экран и звук')
        def refreshVolume():
            try:b.read_volume()
            except Exception:return
            volume.setValue(b.state['volume'])
        self.audioPicker(v,refreshVolume)
        modes=QComboBox();modes.addItems(b.state['modes']);modes.setCurrentText(b.state['mode']);v.addWidget(modes)
        def change():
            try:
                b.do('mode',modes.currentText())
                q=QMessageBox(d);q.setText('Оставить разрешение? Возврат через 15 секунд.');q.setStandardButtons(QMessageBox.StandardButton.Yes|QMessageBox.StandardButton.No)
                QTimer.singleShot(14500,q.reject)
                if q.exec()==QMessageBox.StandardButton.Yes:b.do('confirm',modes.currentText())
                else:b.revert()
            except Exception:self.tell('Не удалось сохранить режим.')
            modes.setCurrentText(b.state['mode'])
        applyMode=self.btn('Применить разрешение',change);v.addWidget(applyMode)
        if not b.modes:
            modes.setEnabled(False);applyMode.setEnabled(False);applyMode.setText('Частота экрана не определена')
        for op,name,mn in [('volume','Громкость',0),('brightness','Яркость',10)]:
            label=QLabel(name);v.addWidget(label);s=QSlider(Qt.Orientation.Horizontal);s.setRange(mn,100);s.setValue(b.state[op]);v.addWidget(s)
            if op=='volume':volume=s
            s.valueChanged.connect(lambda value,l=label,n=name:l.setText(n+'   '+str(value)+'%'))
            def apply(slider=s,k=op):
                try:b.do(k,slider.value())
                except Exception:self.tell('Ошибка настройки.')
            s.sliderReleased.connect(apply)
        d.exec()
    def bluetooth(self):
        d,v=self.dialog('Bluetooth и звук')
        helptext=QLabel('Переведите колонку в режим сопряжения. В списке устройств нажмите «Поиск», выберите колонку и подключите её.')
        helptext.setWordWrap(True);v.addWidget(helptext)
        def manager():
            if PREVIEW:return
            cmd('rfkill','unblock','bluetooth')
            cmd('bluetoothctl','power','on')
            d.accept();self.launch('bluetooth')
        b=self.btn('Найти и подключить устройство',manager);b.setIcon(btIcon());v.addWidget(b)
        self.audioPicker(v)
        v.addWidget(self.btn('Профиль A2DP и громкость',lambda:None if PREVIEW else self.launch('sound')))
        d.exec();d.deleteLater()
    def network(self):
        d,v=self.dialog('Wi-Fi')
        v.addWidget(QLabel('Адрес   '+(self.ip or 'нет подключения')))
        v.addWidget(self.btn('Открыть список сетей',lambda:self.nmtui(d)))
        v.addWidget(self.btn('Включить Wi-Fi',lambda:cmd('nmcli','radio','wifi','on')))
        v.addWidget(self.btn('Отключить Wi-Fi',lambda:cmd('nmcli','radio','wifi','off')))
        d.exec()
    def nmtui(self,d):
        d.accept()
        if not PREVIEW:self.launch('wifi')
    def remote(self):
        if PREVIEW:return
        if (HOME/'token').exists():
            self.pin='Телефон сопряжён'
            return
        try:
            fingerprint,code=(HOME/'pairing').read_text().split()
            self.pin='Отпечаток   '+fingerprint+'\nКод   '+code
        except (OSError,ValueError):self.pin='Запуск приёмника…'
    def tick(self):
        now=QDateTime.currentDateTime()
        self.clock.setText('<b>'+now.toString('HH:mm')+'</b>')
        self.date.setText(QLocale('ru_RU').toString(now.date(),'dddd, d MMMM').upper())
        if PREVIEW:
            self.speed.setText('↓  8,6   ↑  0,4 Мбит/с    ');self.vpn.setText('VPN  ·  выкл');self.wifi.setText('Wi-Fi  ·  Дом');self.clock.setText('<b>20:48</b>');self.date.setText('СУББОТА, 26 ДЕКАБРЯ');return
        if self.busy:return
        self.busy=True
        def worker():
            try:
                ip=lan()
                try:
                    with audio_route.lock:
                        available=dict(outputs())
                        target=self.preferred or next((k for k in available if '.hdmi-stereo' in k),'')
                        if target not in available:target=''
                        if target and self.lastSink!=target:route_audio(target)
                        self.lastSink=target
                except Exception:self.lastSink=''
                rows=cmd('nmcli','-t','-e','no','-f','DEVICE,TYPE,STATE,CONNECTION','device').splitlines()
                active=next((r.split(':',3) for r in rows if ':wifi:connected:' in r or ':ethernet:connected:' in r),None)
                vpn=Path('/sys/class/net/Prizrak').exists()
                rate='';name='Wi-Fi'
                if active:
                    name=('Wi-Fi  ·  '+active[3][:13]) if active[1]=='wifi' else 'Ethernet'
                    folder=Path('/sys/class/net')/active[0]/'statistics'
                    sample=[time.monotonic()]+[int((folder/(s+'_bytes')).read_text()) for s in ('rx','tx')]
                    if self.stats:
                        t=max(.1,sample[0]-self.stats[0])
                        rate='↓ %.1f  ↑ %.1f Мбит/с    '%tuple(max(0,(sample[i]-self.stats[i])*8e-6/t) for i in (1,2))
                    self.stats=sample
                self.eventBus.emit('stats',(ip,name,vpn,rate))
            except Exception:self.eventBus.emit('stats',('', 'Wi-Fi',False,''))
        threading.Thread(target=worker,daemon=True).start()
    def updateStats(self,op,data):
        if op=='stats':
            self.busy=False;ip,name,vpn,rate=data
            self.ip=ip
            self.wifi.setText(name);self.vpn.setText('VPN  ·  '+('TUN активен' if vpn else 'нет TUN'))
            self.speed.setText(rate if self.width()>950 else '')
            self.note.setText('Esc  ·  Рабочий стол Debian' if all(shutil.which(x) for x in ['brave-browser','prizrak-box']) else 'Установка приложений…' if ip else 'Подключите интернет')
            self.remote()
            self.pair.setText('Пульт  ·  '+('Сопряжён' if (HOME/'token').exists() else 'Подключить'))
if __name__=='__main__':
    app=QApplication(sys.argv)
    for file in ('DejaVuSans.ttf',):
        loaded=QFontDatabase.addApplicationFont(str(HERE/file))
        if PREVIEW:assert loaded>=0
    app.setFont(QFont('DejaVu Sans',12))
    if PREVIEW:
        for weight in (QFont.Weight.Normal,QFont.Weight.Bold):
            fm=QFontMetrics(QFont('DejaVu Sans',18,weight))
            assert all(fm.inFont(chr(c)) for c in range(1040,1104))
            assert all(fm.inFont(c) for c in 'Ёё↓↑↗·')
    if not PREVIEW:displays()
    window=Screen()
    if PREVIEW:
        window.show();app.processEvents();window.tiles[0].level=1
        for i in range(5):
            window.wall=i;window.update();app.processEvents();window.grab().save('../preview%d.png'%i)
        window.bluetooth()
        sys.exit(0)
    window.showFullScreen()
    window.motion(False,lambda:None)
    def show(*_):
        window.showFullScreen();window.raise_();window.activateWindow()
    signal.signal(signal.SIGUSR1,show)
    signal.signal(signal.SIGHUP,lambda *_:(show(),QTimer.singleShot(0,window.pairing)))
    signal.signal(signal.SIGTERM,lambda *_:window.close())
    signal.signal(signal.SIGUSR2,lambda *_:(show(),QTimer.singleShot(0,window.settings)))
    sys.exit(app.exec())

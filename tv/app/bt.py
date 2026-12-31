import dbus,dbus.service,dbus.mainloop.glib,socket,threading,select,os,signal
from gi.repository import GLib
UUID='ae882173-793b-4c0a-a789-9837f2745735'
PATH='/tv/eve/Remote'
PROFILE='org.bluez.Profile1'
def relay(bt,local):
    with bt,local:
        try:
            while True:
                ready=select.select([bt,local],[],[],None)[0]
                if not ready:return
                for src in ready:
                    data=src.recv(16384)
                    if not data:return
                    (local if src is bt else bt).sendall(data)
        except OSError:pass
class Remote(dbus.service.Object):
    connections={}
    def drop(self,device):
        old=self.connections.pop(device,None)
        if old is not None:
            try:old.shutdown(socket.SHUT_RDWR)
            except OSError:pass
    @dbus.service.method(PROFILE,in_signature='',out_signature='')
    def Release(self):loop.quit()
    @dbus.service.method(PROFILE,in_signature='oha{sv}',out_signature='')
    def NewConnection(self,device,fd,properties):
        self.drop(device)
        bt=socket.socket(fileno=fd.take())
        self.connections[device]=bt
        try:
            local=socket.create_connection(('127.0.0.1',47471),3)
            local.settimeout(None)
            local.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
            threading.Thread(target=relay,args=(bt,local),daemon=True).start()
        except OSError:bt.close()
    @dbus.service.method(PROFILE,in_signature='o',out_signature='')
    def RequestDisconnection(self,device):self.drop(device)
if __name__=='__main__':
    dbus.mainloop.glib.DBusGMainLoop(set_as_default=True)
    bus=dbus.SystemBus()
    loop=GLib.MainLoop()
    remote=Remote(bus,PATH)
    def owner_changed(name,old,new):
        if old:loop.quit()
    bus.add_signal_receiver(owner_changed,signal_name='NameOwnerChanged',dbus_interface='org.freedesktop.DBus',arg0='org.bluez')
    manager=dbus.Interface(bus.get_object('org.bluez','/org/bluez'),'org.bluez.ProfileManager1')
    manager.RegisterProfile(PATH,UUID,{'Name':'EVE TV Remote','Role':'server','Channel':dbus.UInt16(17),'RequireAuthentication':dbus.Boolean(True),'RequireAuthorization':dbus.Boolean(False)})
    GLib.unix_signal_add(GLib.PRIORITY_DEFAULT,signal.SIGTERM,loop.quit)
    try:loop.run()
    finally:manager.UnregisterProfile(PATH)


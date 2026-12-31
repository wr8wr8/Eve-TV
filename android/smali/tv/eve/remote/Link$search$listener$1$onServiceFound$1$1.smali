.class public final Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;
.super Ljava/lang/Object;
.source "Link.kt"

# interfaces
.implements Landroid/net/nsd/NsdManager$ResolveListener;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Ltv/eve/remote/Link$search$listener$1;->onServiceFound(Landroid/net/nsd/NsdServiceInfo;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x19
    name = null
.end annotation

.annotation runtime Lkotlin/Metadata;
    d1 = {
        "\u0000\u001d\n\u0000\n\u0002\u0018\u0002\n\u0000\n\u0002\u0010\u0002\n\u0000\n\u0002\u0018\u0002\n\u0000\n\u0002\u0010\u0008\n\u0000*\u0001\u0000\u0008\n\u0018\u00002\u00020\u0001J\u0018\u0010\u0002\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u00052\u0006\u0010\u0006\u001a\u00020\u0007H\u0016J\u0010\u0010\u0008\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u0005H\u0016"
    }
    d2 = {
        "tv/eve/remote/Link$search$listener$1$onServiceFound$1$1",
        "Landroid/net/nsd/NsdManager$ResolveListener;",
        "onResolveFailed",
        "",
        "i",
        "Landroid/net/nsd/NsdServiceInfo;",
        "n",
        "",
        "onServiceResolved"
    }
    k = 0x1
    mv = {
        0x2,
        0x1,
        0x0
    }
    xi = 0x30
.end annotation


# instance fields
.field final synthetic $owner:Ltv/eve/remote/Link$search$listener$1;

.field final synthetic this$0:Ltv/eve/remote/Link;


# direct methods
.method public static synthetic $r8$lambda$24P0DaGBjJpnsOY7fqfEXA-KmVA(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;Ljava/net/InetAddress;)V
    .locals 0

    invoke-static {p0, p1, p2}, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->onServiceResolved$lambda$0(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;Ljava/net/InetAddress;)V

    return-void
.end method

.method constructor <init>(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;)V
    .locals 0
    .param p1, "$receiver"    # Ltv/eve/remote/Link;
    .param p2, "$owner"    # Ltv/eve/remote/Link$search$listener$1;

    iput-object p1, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->this$0:Ltv/eve/remote/Link;

    iput-object p2, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->$owner:Ltv/eve/remote/Link$search$listener$1;

    .line 38
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method private static final onServiceResolved$lambda$0(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;Ljava/net/InetAddress;)V
    .locals 3
    .param p0, "this$0"    # Ltv/eve/remote/Link;
    .param p1, "$owner"    # Ltv/eve/remote/Link$search$listener$1;
    .param p2, "$a"    # Ljava/net/InetAddress;

    .line 43
    invoke-static {p0}, Ltv/eve/remote/Link;->access$getScan$p(Ltv/eve/remote/Link;)Landroid/net/nsd/NsdManager$DiscoveryListener;

    move-result-object v0

    if-ne v0, p1, :cond_1

    invoke-virtual {p0}, Ltv/eve/remote/Link;->getReceive()Lkotlin/jvm/functions/Function2;

    move-result-object v0

    move-object v1, p2

    check-cast v1, Ljava/net/Inet4Address;

    invoke-virtual {v1}, Ljava/net/Inet4Address;->getHostAddress()Ljava/lang/String;

    move-result-object v1

    if-nez v1, :cond_0

    const-string v1, ""

    :cond_0
    const-string v2, "found"

    invoke-interface {v0, v2, v1}, Lkotlin/jvm/functions/Function2;->invoke(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_1
    return-void
.end method


# virtual methods
.method public onResolveFailed(Landroid/net/nsd/NsdServiceInfo;I)V
    .locals 1
    .param p1, "i"    # Landroid/net/nsd/NsdServiceInfo;
    .param p2, "n"    # I

    const-string v0, "i"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 39
    return-void
.end method

.method public onServiceResolved(Landroid/net/nsd/NsdServiceInfo;)V
    .locals 5
    .param p1, "i"    # Landroid/net/nsd/NsdServiceInfo;

    const-string v0, "i"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 41
    invoke-virtual {p1}, Landroid/net/nsd/NsdServiceInfo;->getHost()Ljava/net/InetAddress;

    move-result-object v0

    .line 42
    .local v0, "a":Ljava/net/InetAddress;
    instance-of v1, v0, Ljava/net/Inet4Address;

    if-eqz v1, :cond_0

    move-object v1, v0

    check-cast v1, Ljava/net/Inet4Address;

    invoke-virtual {v1}, Ljava/net/Inet4Address;->isSiteLocalAddress()Z

    move-result v1

    if-eqz v1, :cond_0

    invoke-virtual {p1}, Landroid/net/nsd/NsdServiceInfo;->getPort()I

    move-result v1

    const v2, 0xb96f

    if-ne v1, v2, :cond_0

    .line 43
    iget-object v1, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->this$0:Ltv/eve/remote/Link;

    invoke-static {v1}, Ltv/eve/remote/Link;->access$getUi$p(Ltv/eve/remote/Link;)Landroid/os/Handler;

    move-result-object v1

    iget-object v2, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->this$0:Ltv/eve/remote/Link;

    iget-object v3, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->$owner:Ltv/eve/remote/Link$search$listener$1;

    new-instance v4, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;

    invoke-direct {v4, v2, v3, v0}, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;-><init>(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;Ljava/net/InetAddress;)V

    invoke-virtual {v1, v4}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    .line 44
    :cond_0
    return-void
.end method

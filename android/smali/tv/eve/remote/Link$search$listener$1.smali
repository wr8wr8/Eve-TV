.class public final Ltv/eve/remote/Link$search$listener$1;
.super Ljava/lang/Object;
.source "Link.kt"

# interfaces
.implements Landroid/net/nsd/NsdManager$DiscoveryListener;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Ltv/eve/remote/Link;->search()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x19
    name = null
.end annotation

.annotation system Ldalvik/annotation/SourceDebugExtension;
    value = "SMAP\nLink.kt\nKotlin\n*S Kotlin\n*F\n+ 1 Link.kt\ntv/eve/remote/Link$search$listener$1\n+ 2 fake.kt\nkotlin/jvm/internal/FakeKt\n*L\n1#1,127:1\n1#2:128\n*E\n"
.end annotation

.annotation runtime Lkotlin/Metadata;
    d1 = {
        "\u0000\'\n\u0000\n\u0002\u0018\u0002\n\u0000\n\u0002\u0010\u0002\n\u0000\n\u0002\u0010\u000e\n\u0002\u0008\u0003\n\u0002\u0010\u0008\n\u0002\u0008\u0003\n\u0002\u0018\u0002\n\u0000*\u0001\u0000\u0008\n\u0018\u00002\u00020\u0001J\u0010\u0010\u0002\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u0005H\u0016J\u0010\u0010\u0006\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u0005H\u0016J\u0018\u0010\u0007\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u00052\u0006\u0010\u0008\u001a\u00020\tH\u0016J\u0018\u0010\n\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u00052\u0006\u0010\u0008\u001a\u00020\tH\u0016J\u0010\u0010\u000b\u001a\u00020\u00032\u0006\u0010\u000c\u001a\u00020\rH\u0016J\u0010\u0010\u000e\u001a\u00020\u00032\u0006\u0010\u000c\u001a\u00020\rH\u0016"
    }
    d2 = {
        "tv/eve/remote/Link$search$listener$1",
        "Landroid/net/nsd/NsdManager$DiscoveryListener;",
        "onDiscoveryStarted",
        "",
        "s",
        "",
        "onDiscoveryStopped",
        "onStartDiscoveryFailed",
        "n",
        "",
        "onStopDiscoveryFailed",
        "onServiceLost",
        "i",
        "Landroid/net/nsd/NsdServiceInfo;",
        "onServiceFound"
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
.field final synthetic this$0:Ltv/eve/remote/Link;


# direct methods
.method constructor <init>(Ltv/eve/remote/Link;)V
    .locals 0
    .param p1, "$receiver"    # Ltv/eve/remote/Link;

    iput-object p1, p0, Ltv/eve/remote/Link$search$listener$1;->this$0:Ltv/eve/remote/Link;

    .line 30
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public onDiscoveryStarted(Ljava/lang/String;)V
    .locals 1
    .param p1, "s"    # Ljava/lang/String;

    const-string v0, "s"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 31
    return-void
.end method

.method public onDiscoveryStopped(Ljava/lang/String;)V
    .locals 1
    .param p1, "s"    # Ljava/lang/String;

    const-string v0, "s"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 32
    return-void
.end method

.method public onServiceFound(Landroid/net/nsd/NsdServiceInfo;)V
    .locals 6
    .param p1, "i"    # Landroid/net/nsd/NsdServiceInfo;

    const-string v0, "i"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 37
    move-object v0, p0

    .line 38
    .local v0, "owner":Ltv/eve/remote/Link$search$listener$1;
    iget-object v1, p0, Ltv/eve/remote/Link$search$listener$1;->this$0:Ltv/eve/remote/Link;

    :try_start_0
    sget-object v2, Lkotlin/Result;->Companion:Lkotlin/Result$Companion;

    move-object v2, p0

    check-cast v2, Ltv/eve/remote/Link$search$listener$1;

    .line 128
    .local v2, "$this$onServiceFound_u24lambda_u240":Ltv/eve/remote/Link$search$listener$1;
    const/4 v3, 0x0

    .line 38
    .local v3, "$i$a$-runCatching-Link$search$listener$1$onServiceFound$1":I
    invoke-static {v1}, Ltv/eve/remote/Link;->access$getNsd(Ltv/eve/remote/Link;)Landroid/net/nsd/NsdManager;

    move-result-object v4

    new-instance v5, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;

    invoke-direct {v5, v1, v0}, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;-><init>(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;)V

    check-cast v5, Landroid/net/nsd/NsdManager$ResolveListener;

    invoke-virtual {v4, p1, v5}, Landroid/net/nsd/NsdManager;->resolveService(Landroid/net/nsd/NsdServiceInfo;Landroid/net/nsd/NsdManager$ResolveListener;)V

    .line 45
    nop

    .end local v2    # "$this$onServiceFound_u24lambda_u240":Ltv/eve/remote/Link$search$listener$1;
    .end local v3    # "$i$a$-runCatching-Link$search$listener$1$onServiceFound$1":I
    sget-object v1, Lkotlin/Unit;->INSTANCE:Lkotlin/Unit;

    .line 38
    invoke-static {v1}, Lkotlin/Result;->constructor-impl(Ljava/lang/Object;)Ljava/lang/Object;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v1

    sget-object v2, Lkotlin/Result;->Companion:Lkotlin/Result$Companion;

    invoke-static {v1}, Lkotlin/ResultKt;->createFailure(Ljava/lang/Throwable;)Ljava/lang/Object;

    move-result-object v1

    invoke-static {v1}, Lkotlin/Result;->constructor-impl(Ljava/lang/Object;)Ljava/lang/Object;

    .line 46
    :goto_0
    return-void
.end method

.method public onServiceLost(Landroid/net/nsd/NsdServiceInfo;)V
    .locals 1
    .param p1, "i"    # Landroid/net/nsd/NsdServiceInfo;

    const-string v0, "i"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 35
    return-void
.end method

.method public onStartDiscoveryFailed(Ljava/lang/String;I)V
    .locals 1
    .param p1, "s"    # Ljava/lang/String;
    .param p2, "n"    # I

    const-string v0, "s"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 33
    return-void
.end method

.method public onStopDiscoveryFailed(Ljava/lang/String;I)V
    .locals 1
    .param p1, "s"    # Ljava/lang/String;
    .param p2, "n"    # I

    const-string v0, "s"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 34
    return-void
.end method

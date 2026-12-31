.class public final Ltv/eve/remote/Main$changeMode$countdown$1;
.super Landroid/os/CountDownTimer;
.source "Main.kt"


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Ltv/eve/remote/Main;->changeMode(Ljava/lang/String;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x19
    name = null
.end annotation

.annotation runtime Lkotlin/Metadata;
    d1 = {
        "\u0000\u0017\n\u0000\n\u0002\u0018\u0002\n\u0000\n\u0002\u0010\u0002\n\u0000\n\u0002\u0010\t\n\u0000*\u0001\u0000\u0008\n\u0018\u00002\u00020\u0001J\u0010\u0010\u0002\u001a\u00020\u00032\u0006\u0010\u0004\u001a\u00020\u0005H\u0016J\u0008\u0010\u0006\u001a\u00020\u0003H\u0016"
    }
    d2 = {
        "tv/eve/remote/Main$changeMode$countdown$1",
        "Landroid/os/CountDownTimer;",
        "onTick",
        "",
        "ms",
        "",
        "onFinish"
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
.field final synthetic $d:Landroid/app/AlertDialog;

.field final synthetic $next:Ljava/lang/String;


# direct methods
.method constructor <init>(Landroid/app/AlertDialog;Ljava/lang/String;)V
    .locals 4
    .param p1, "$d"    # Landroid/app/AlertDialog;
    .param p2, "$next"    # Ljava/lang/String;

    iput-object p1, p0, Ltv/eve/remote/Main$changeMode$countdown$1;->$d:Landroid/app/AlertDialog;

    iput-object p2, p0, Ltv/eve/remote/Main$changeMode$countdown$1;->$next:Ljava/lang/String;

    .line 402
    const-wide/16 v0, 0x3a98

    const-wide/16 v2, 0x3e8

    invoke-direct {p0, v0, v1, v2, v3}, Landroid/os/CountDownTimer;-><init>(JJ)V

    return-void
.end method


# virtual methods
.method public onFinish()V
    .locals 1

    .line 404
    iget-object v0, p0, Ltv/eve/remote/Main$changeMode$countdown$1;->$d:Landroid/app/AlertDialog;

    invoke-virtual {v0}, Landroid/app/AlertDialog;->dismiss()V

    return-void
.end method

.method public onTick(J)V
    .locals 6
    .param p1, "ms"    # J

    .line 403
    iget-object v0, p0, Ltv/eve/remote/Main$changeMode$countdown$1;->$d:Landroid/app/AlertDialog;

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    iget-object v2, p0, Ltv/eve/remote/Main$changeMode$countdown$1;->$next:Ljava/lang/String;

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v1

    const-string v2, "\n\u0412\u043e\u0437\u0432\u0440\u0430\u0442 \u0447\u0435\u0440\u0435\u0437 "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v1

    const/16 v2, 0x3e7

    int-to-long v2, v2

    add-long/2addr v2, p1

    const/16 v4, 0x3e8

    int-to-long v4, v4

    div-long/2addr v2, v4

    invoke-virtual {v1, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    move-result-object v1

    const-string v2, " \u0441"

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v1

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    check-cast v1, Ljava/lang/CharSequence;

    invoke-virtual {v0, v1}, Landroid/app/AlertDialog;->setMessage(Ljava/lang/CharSequence;)V

    return-void
.end method

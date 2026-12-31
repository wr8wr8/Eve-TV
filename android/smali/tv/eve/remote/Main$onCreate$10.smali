.class public final Ltv/eve/remote/Main$onCreate$10;
.super Ljava/lang/Object;
.source "Main.kt"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Ltv/eve/remote/Main;->onCreate(Landroid/os/Bundle;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x19
    name = null
.end annotation

.annotation runtime Lkotlin/Metadata;
    d1 = {
        "\u0000\u000f\n\u0000\n\u0002\u0018\u0002\n\u0000\n\u0002\u0010\u0002*\u0001\u0000\u0008\n\u0018\u00002\u00020\u0001J\u0008\u0010\u0002\u001a\u00020\u0003H\u0016"
    }
    d2 = {
        "tv/eve/remote/Main$onCreate$10",
        "Ljava/lang/Runnable;",
        "run",
        ""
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
.field final synthetic this$0:Ltv/eve/remote/Main;


# direct methods
.method constructor <init>(Ltv/eve/remote/Main;)V
    .locals 0
    .param p1, "$receiver"    # Ltv/eve/remote/Main;

    iput-object p1, p0, Ltv/eve/remote/Main$onCreate$10;->this$0:Ltv/eve/remote/Main;

    .line 173
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    .line 174
    iget-object v0, p0, Ltv/eve/remote/Main$onCreate$10;->this$0:Ltv/eve/remote/Main;

    invoke-virtual {v0}, Ltv/eve/remote/Main;->getLive()Z

    move-result v0

    if-eqz v0, :cond_0

    iget-object v0, p0, Ltv/eve/remote/Main$onCreate$10;->this$0:Ltv/eve/remote/Main;

    invoke-virtual {v0}, Ltv/eve/remote/Main;->getDemo()Z

    move-result v0

    if-nez v0, :cond_0

    iget-object v0, p0, Ltv/eve/remote/Main$onCreate$10;->this$0:Ltv/eve/remote/Main;

    invoke-virtual {v0}, Ltv/eve/remote/Main;->getLink()Ltv/eve/remote/Link;

    move-result-object v0

    const/4 v1, 0x0

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    const-string v2, "ping"

    invoke-virtual {v0, v2, v1}, Ltv/eve/remote/Link;->send(Ljava/lang/String;Ljava/lang/Object;)V

    :cond_0
    iget-object v0, p0, Ltv/eve/remote/Main$onCreate$10;->this$0:Ltv/eve/remote/Main;

    invoke-virtual {v0}, Ltv/eve/remote/Main;->getUi()Landroid/os/Handler;

    move-result-object v0

    move-object v1, p0

    check-cast v1, Ljava/lang/Runnable;

    const-wide/16 v2, 0x3a98

    invoke-virtual {v0, v1, v2, v3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    return-void
.end method

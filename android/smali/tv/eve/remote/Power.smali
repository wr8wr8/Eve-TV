.class public final Ltv/eve/remote/Power;
.super Ljava/lang/Object;
.source "Power.kt"


# annotations
.annotation runtime Lkotlin/Metadata;
    d1 = {
        "\u0000 \n\u0002\u0018\u0002\n\u0002\u0010\u0000\n\u0002\u0008\u0003\n\u0002\u0010\u000e\n\u0002\u0008\u0006\n\u0002\u0010\u000b\n\u0002\u0008\u0008\n\u0002\u0010\u0002\u0018\u00002\u00020\u0001B\u0007\u00a2\u0006\u0004\u0008\u0002\u0010\u0003J\u0008\u0010\u0013\u001a\u0004\u0018\u00010\u0005J\u000e\u0010\u0014\u001a\u00020\u00152\u0006\u0010\u0004\u001a\u00020\u0005R\u001e\u0010\u0006\u001a\u00020\u00052\u0006\u0010\u0004\u001a\u00020\u0005@BX\u0086\u000e\u00a2\u0006\u0008\n\u0000\u001a\u0004\u0008\u0007\u0010\u0008R\"\u0010\t\u001a\u0004\u0018\u00010\u00052\u0008\u0010\u0004\u001a\u0004\u0018\u00010\u0005@BX\u0086\u000e\u00a2\u0006\u0008\n\u0000\u001a\u0004\u0008\n\u0010\u0008R\u0011\u0010\u000b\u001a\u00020\u000c8F\u00a2\u0006\u0006\u001a\u0004\u0008\r\u0010\u000eR\u0011\u0010\u000f\u001a\u00020\u00058F\u00a2\u0006\u0006\u001a\u0004\u0008\u0010\u0010\u0008R\u0011\u0010\u0011\u001a\u00020\u00058F\u00a2\u0006\u0006\u001a\u0004\u0008\u0012\u0010\u0008"
    }
    d2 = {
        "Ltv/eve/remote/Power;",
        "",
        "<init>",
        "()V",
        "value",
        "",
        "status",
        "getStatus",
        "()Ljava/lang/String;",
        "pending",
        "getPending",
        "locked",
        "",
        "getLocked",
        "()Z",
        "button",
        "getButton",
        "label",
        "getLabel",
        "request",
        "update",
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
.field private pending:Ljava/lang/String;

.field private status:Ljava/lang/String;


# direct methods
.method public constructor <init>()V
    .locals 1

    .line 4
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    .line 5
    const-string v0, "unknown"

    iput-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    .line 4
    return-void
.end method


# virtual methods
.method public final getButton()Ljava/lang/String;
    .locals 2

    .line 10
    nop

    .line 11
    iget-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    if-eqz v0, :cond_0

    const-string v0, "\u041f\u043e\u0434\u043e\u0436\u0434\u0438\u0442\u0435\u2026"

    goto :goto_0

    .line 12
    :cond_0
    iget-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    const-string v1, "on"

    invoke-static {v0, v1}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    const-string v0, "\u0412\u044b\u043a\u043b\u044e\u0447\u0438\u0442\u044c"

    goto :goto_0

    .line 13
    :cond_1
    iget-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    const-string v1, "standby"

    invoke-static {v0, v1}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_2

    const-string v0, "\u0412\u043a\u043b\u044e\u0447\u0438\u0442\u044c"

    goto :goto_0

    .line 14
    :cond_2
    const-string v0, "\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u0441\u0442\u0430\u0442\u0443\u0441"

    .line 15
    :goto_0
    return-object v0
.end method

.method public final getLabel()Ljava/lang/String;
    .locals 4

    .line 16
    iget-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    const-string v1, "standby"

    const-string v2, "on"

    if-eqz v0, :cond_3

    invoke-virtual {v0}, Ljava/lang/String;->hashCode()I

    move-result v3

    sparse-switch v3, :sswitch_data_0

    goto :goto_0

    :sswitch_0
    invoke-virtual {v0, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_0

    goto :goto_0

    .line 17
    :cond_0
    const-string v0, "\u0412\u043a\u043b\u044e\u0447\u0430\u0435\u0442\u0441\u044f\u2026"

    goto :goto_1

    .line 16
    :sswitch_1
    const-string v3, "status"

    invoke-virtual {v0, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_1

    goto :goto_0

    .line 19
    :cond_1
    const-string v0, "\u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430\u2026"

    goto :goto_1

    .line 16
    :sswitch_2
    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_2

    goto :goto_0

    .line 18
    :cond_2
    const-string v0, "\u041f\u0435\u0440\u0435\u0445\u043e\u0434 \u0432 \u043e\u0436\u0438\u0434\u0430\u043d\u0438\u0435\u2026"

    goto :goto_1

    .line 20
    :cond_3
    :goto_0
    iget-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    .line 21
    invoke-static {v0, v2}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_4

    const-string v0, "\u0412\u043a\u043b\u044e\u0447\u0435\u043d\u0430"

    goto :goto_1

    .line 22
    :cond_4
    invoke-static {v0, v1}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_5

    const-string v0, "\u0412 \u043e\u0436\u0438\u0434\u0430\u043d\u0438\u0438"

    goto :goto_1

    .line 23
    :cond_5
    const-string v0, "\u0421\u0442\u0430\u0442\u0443\u0441 \u043d\u0435\u0438\u0437\u0432\u0435\u0441\u0442\u0435\u043d"

    .line 25
    :goto_1
    return-object v0

    nop

    :sswitch_data_0
    .sparse-switch
        -0x7116cd53 -> :sswitch_2
        -0x3532300e -> :sswitch_1
        0xddf -> :sswitch_0
    .end sparse-switch
.end method

.method public final getLocked()Z
    .locals 2

    .line 9
    iget-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    if-nez v0, :cond_1

    iget-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    const-string v1, "standby"

    invoke-static {v0, v1}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    const/4 v0, 0x0

    goto :goto_1

    :cond_1
    :goto_0
    const/4 v0, 0x1

    :goto_1
    return v0
.end method

.method public final getPending()Ljava/lang/String;
    .locals 1

    .line 7
    iget-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    return-object v0
.end method

.method public final getStatus()Ljava/lang/String;
    .locals 1

    .line 5
    iget-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    return-object v0
.end method

.method public final request()Ljava/lang/String;
    .locals 4

    .line 27
    iget-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    if-eqz v0, :cond_0

    const/4 v0, 0x0

    return-object v0

    .line 28
    :cond_0
    iget-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    const-string v1, "on"

    invoke-static {v0, v1}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v2

    const-string v3, "standby"

    if-eqz v2, :cond_1

    move-object v1, v3

    goto :goto_0

    :cond_1
    invoke-static {v0, v3}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_2

    goto :goto_0

    :cond_2
    const-string v1, "status"

    :goto_0
    iput-object v1, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    .line 29
    iget-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    return-object v0
.end method

.method public final update(Ljava/lang/String;)V
    .locals 1
    .param p1, "value"    # Ljava/lang/String;

    const-string v0, "value"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    .line 32
    const-string v0, "on"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_1

    const-string v0, "standby"

    invoke-static {p1, v0}, Lkotlin/jvm/internal/Intrinsics;->areEqual(Ljava/lang/Object;Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    const-string v0, "unknown"

    goto :goto_1

    :cond_1
    :goto_0
    move-object v0, p1

    :goto_1
    iput-object v0, p0, Ltv/eve/remote/Power;->status:Ljava/lang/String;

    .line 33
    const/4 v0, 0x0

    iput-object v0, p0, Ltv/eve/remote/Power;->pending:Ljava/lang/String;

    .line 34
    return-void
.end method

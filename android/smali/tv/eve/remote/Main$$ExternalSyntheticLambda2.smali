.class public final synthetic Ltv/eve/remote/Main$$ExternalSyntheticLambda2;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Lkotlin/jvm/functions/Function0;


# instance fields
.field public final synthetic f$0:Ltv/eve/remote/Main;


# direct methods
.method public synthetic constructor <init>(Ltv/eve/remote/Main;)V
    .locals 0

    .line 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Ltv/eve/remote/Main$$ExternalSyntheticLambda2;->f$0:Ltv/eve/remote/Main;

    return-void
.end method


# virtual methods
.method public final invoke()Ljava/lang/Object;
    .locals 1

    .line 0
    iget-object v0, p0, Ltv/eve/remote/Main$$ExternalSyntheticLambda2;->f$0:Ltv/eve/remote/Main;

    invoke-static {v0}, Ltv/eve/remote/Main;->$r8$lambda$spM8h6ZS4aXXXKy7mrBW-RLfx_A(Ltv/eve/remote/Main;)Landroid/content/SharedPreferences;

    move-result-object v0

    return-object v0
.end method

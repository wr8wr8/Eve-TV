.class public final synthetic Ltv/eve/remote/Main$$ExternalSyntheticLambda48;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Lkotlin/jvm/functions/Function1;


# instance fields
.field public final synthetic f$0:Ltv/eve/remote/Main;


# direct methods
.method public synthetic constructor <init>(Ltv/eve/remote/Main;)V
    .locals 0

    .line 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Ltv/eve/remote/Main$$ExternalSyntheticLambda48;->f$0:Ltv/eve/remote/Main;

    return-void
.end method


# virtual methods
.method public final invoke(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 1

    .line 0
    iget-object v0, p0, Ltv/eve/remote/Main$$ExternalSyntheticLambda48;->f$0:Ltv/eve/remote/Main;

    check-cast p1, Ljava/lang/Integer;

    invoke-virtual {p1}, Ljava/lang/Integer;->intValue()I

    move-result p1

    invoke-static {v0, p1}, Ltv/eve/remote/Main;->$r8$lambda$PLfrcTxQZwad6SyI6I21Vi6V5kI(Ltv/eve/remote/Main;I)Lkotlin/Unit;

    move-result-object p1

    return-object p1
.end method

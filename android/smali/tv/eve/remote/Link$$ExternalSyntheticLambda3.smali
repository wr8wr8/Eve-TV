.class public final synthetic Ltv/eve/remote/Link$$ExternalSyntheticLambda3;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Lkotlin/jvm/functions/Function0;


# instance fields
.field public final synthetic f$0:Landroid/content/Context;


# direct methods
.method public synthetic constructor <init>(Landroid/content/Context;)V
    .locals 0

    .line 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda3;->f$0:Landroid/content/Context;

    return-void
.end method


# virtual methods
.method public final invoke()Ljava/lang/Object;
    .locals 1

    .line 0
    iget-object v0, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda3;->f$0:Landroid/content/Context;

    invoke-static {v0}, Ltv/eve/remote/Link;->$r8$lambda$lmAtt49a3iF7WqncllGzSZkutvs(Landroid/content/Context;)Landroid/net/nsd/NsdManager;

    move-result-object v0

    return-object v0
.end method

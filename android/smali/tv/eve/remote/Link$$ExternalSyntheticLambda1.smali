.class public final synthetic Ltv/eve/remote/Link$$ExternalSyntheticLambda1;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Ljava/lang/Runnable;


# instance fields
.field public final synthetic f$0:Ljava/lang/String;

.field public final synthetic f$1:Ltv/eve/remote/Link;

.field public final synthetic f$2:Z

.field public final synthetic f$3:I


# direct methods
.method public synthetic constructor <init>(Ljava/lang/String;Ltv/eve/remote/Link;ZI)V
    .locals 0

    .line 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$0:Ljava/lang/String;

    iput-object p2, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$1:Ltv/eve/remote/Link;

    iput-boolean p3, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$2:Z

    iput p4, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$3:I

    return-void
.end method


# virtual methods
.method public final run()V
    .locals 4

    .line 0
    iget-object v0, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$0:Ljava/lang/String;

    iget-object v1, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$1:Ltv/eve/remote/Link;

    iget-boolean v2, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$2:Z

    iget v3, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda1;->f$3:I

    invoke-static {v0, v1, v2, v3}, Ltv/eve/remote/Link;->$r8$lambda$Lg7IL_TZU83WpMe3gCkFCZmy63s(Ljava/lang/String;Ltv/eve/remote/Link;ZI)V

    return-void
.end method

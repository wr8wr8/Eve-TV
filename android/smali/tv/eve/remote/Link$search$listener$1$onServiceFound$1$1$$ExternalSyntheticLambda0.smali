.class public final synthetic Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Ljava/lang/Runnable;


# instance fields
.field public final synthetic f$0:Ltv/eve/remote/Link;

.field public final synthetic f$1:Ltv/eve/remote/Link$search$listener$1;

.field public final synthetic f$2:Ljava/net/InetAddress;


# direct methods
.method public synthetic constructor <init>(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;Ljava/net/InetAddress;)V
    .locals 0

    .line 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;->f$0:Ltv/eve/remote/Link;

    iput-object p2, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;->f$1:Ltv/eve/remote/Link$search$listener$1;

    iput-object p3, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;->f$2:Ljava/net/InetAddress;

    return-void
.end method


# virtual methods
.method public final run()V
    .locals 3

    .line 0
    iget-object v0, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;->f$0:Ltv/eve/remote/Link;

    iget-object v1, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;->f$1:Ltv/eve/remote/Link$search$listener$1;

    iget-object v2, p0, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1$$ExternalSyntheticLambda0;->f$2:Ljava/net/InetAddress;

    invoke-static {v0, v1, v2}, Ltv/eve/remote/Link$search$listener$1$onServiceFound$1$1;->$r8$lambda$24P0DaGBjJpnsOY7fqfEXA-KmVA(Ltv/eve/remote/Link;Ltv/eve/remote/Link$search$listener$1;Ljava/net/InetAddress;)V

    return-void
.end method

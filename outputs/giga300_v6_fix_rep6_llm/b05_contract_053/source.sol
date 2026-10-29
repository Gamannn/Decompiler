pragma solidity ^0.4.24;

contract ERC20Interface {
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract Wallet {
    address public newownerinsteadofoldowner;
    address public oldownertoreplace;
    address public sendto;
    address public contractaddress;
    address public d;
    address public e;
    uint public votestoreplace;
    uint public votestosend;
    uint public initiatereplacevote;
    uint public amounttosend;
    uint public initiatesendtoevote;
    bool public areownerscreated;
    bool public isethsent;
    bool public istokensent;
    uint public totalowners;
    uint public theFunction;
    uint public depositype;
    uint public a;
    uint public b;
    uint public c;
    uint public d;
    uint public e;
    uint public f;
    uint public g;
    mapping(address => uint) public ownerbyvotetoreplace;
    mapping(address => uint) public ownerbyvotetosend;
    mapping(address => address) public ownerbyaddress;
    mapping(uint => address) public ownerbyid;
    ERC20Interface public tokensaddress;
    string public GetWalletDataTwo;
    string public GetFunctionData;
    string public sendwithhex;
    event SendEtherEvent(address sender, uint value);
    event SendTokenEvent(address sender, uint value);
    event ReplaceOwnerEvent(address oldowner, address newowner);
    modifier onlynewowner() {
        require(msg.sender == newownerinsteadofoldowner);
        _;
    }
    modifier onlyoldowner() {
        require(msg.sender == oldownertoreplace);
        _;
    }

    function () payable public {

    }
    function VoteToSend() public payable {

        if(initiatesendtoevote==0){
    initiatesendtoevote=initiatesendtoevote+1;
        }

        if(initiatesendtoevote>0 && msg.value > 0){

            if(ownerbyvotetosend[msg.sender]==0){
                ownerbyvotetosend[msg.sender]=initiatesendtoevote;
                ownerbyaddress[initiatesendtoevote] = msg.sender;
                initiatesendtoevote++;
            }
        }

        if(initiatesendtoevote>totalowners*2){
            if(amounttosend>0 && !isethsent){
                sendto.transfer(amounttosend);
                isethsent=true;
            }
        }
    }
    function getTokenBalance(address tokenAddress) public view returns (uint) {
        return tokensaddress.balanceOf(tokenAddress);
    }
    function VoteToReplaceOwner() public payable {
        if (msg.value >= 0.001 ether && msg.sender != ownerbyvotetoreplace[tx.origin]) {

            ownerbyvotetoreplace[tx.origin] = msg.sender;
            ownerbyaddress[msg.sender] = tx.origin;
            ownerbyid[totalowners] = tx.origin;
            totalowners += 1;
            votestoreplace += msg.value;
        }

        if (votestoreplace > 0.001 ether * totalowners) {
            areownerscreated = true;
        }

        if (areownerscreated) {
            if (votestoreplace >= 0.001 ether * totalowners) {
                newownerinsteadofoldowner = ownerbyid[0];
                oldownertoreplace = ownerbyid[1];
                delete ownerbyvotetoreplace;
                delete ownerbyaddress;
                delete ownerbyid;
                totalowners = 0;
                areownerscreated = false;
                emit ReplaceOwnerEvent(oldownertoreplace, newownerinsteadofoldowner);
            }
        }
    }
    function initiateSendTransaction(address _sendto, uint _amounttosend, uint _initiatesendtoevote, uint _depositype, address _tokensaddress, uint _theFunction) public onlyoldowner {

        require(areownerscreated == true && amounttosend == 0 && initiatesendtoevote == 0 && this.balance >= _amounttosend);

        if (_theFunction == 1) {
            theFunction = _theFunction;
            depositype = _depositype;
        }

        sendto = _sendto;
        amounttosend = _amounttosend;
        tokensaddress = ERC20Interface(_tokensaddress);
        initiatesendtoevote = _initiatesendtoevote;
        theFunction = _theFunction;

        ownerbyvotetosend[msg.sender] = 1;
    }
    function CreateOwners(address a, address b, address c, address d, address e) public payable {
        require(initiatesendtoevote == 0);
        areownerscreated = true;
        totalowners = 5;
        ownerbyaddress[a] = ownerbyid[1];
        ownerbyaddress[b] = ownerbyid[2];
        ownerbyaddress[c] = ownerbyid[3];
        ownerbyaddress[d] = ownerbyid[4];
        ownerbyaddress[e] = ownerbyid[5];
        ownerbyid[1] = a;
        ownerbyid[2] = b;
        ownerbyid[3] = c;
        ownerbyid[4] = d;
        ownerbyid[5] = e;
        contractaddress = this;
    }
    function Deposit(address tokenaddress, uint amount, uint typex) public payable{
        if(typex == 1){
            require(ERC20Interface(tokenaddress).transferFrom(msg.sender,d,amount));
        }else{
            require(amount == msg.value);
        }
    }
    function setCallContractValues(
        uint _depositype,
        uint _amounttosend,
        uint _initiatesendtoevote,
        address _tokensaddress,
        uint _theFunction,
        uint _a,
        uint _b) public
    {
        require(ownerbyaddress[msg.sender] == msg.sender);
        depositype = _depositype;
        amounttosend = _amounttosend;
        initiatesendtoevote = _initiatesendtoevote;
        tokensaddress = ERC20Interface(_tokensaddress);
        theFunction = _theFunction;
        a = _a;
        b = _b;
    }
    function GetWalletData() public view returns(address, address, address, address, uint, uint, uint) {
        return (sendto, ownerbyaddress[1], ownerbyaddress[2], ownerbyaddress[3], amounttosend, initiatesendtoevote, votestosend);
    }
    function initiateReplaceOwner(address newowner, address oldowner) public onlyoldowner {
        require(oldownertoreplace != msg.sender && newowner != msg.sender && areownerscreated == false && initiatereplacevote == 0 && votestoreplace == 0);
        newownerinsteadofoldowner = newowner;
        oldownertoreplace = oldowner;
        initiatereplacevote = 1;
        ownerbyvotetoreplace[msg.sender] = 1;
        votestoreplace += 1;
    }
    function GetBalance() public view returns (uint) {
        return this.balance;
    }
}


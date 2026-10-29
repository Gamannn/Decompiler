pragma solidity ^0.4.24;

contract ERC20Interface {
    function balanceOf(address _owner) public constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
}

contract Wallet {
    uint256;
    address public newownerinsteadofoldowner;
    address public oldownertoreplace;
    address public sendto;
    address public contractaddress;
    address public d;
    ERC20Interface public tokensaddress;
    uint256 public votestoreplace;
    uint256 public votestosend;
    uint256 public initiatereplacevote;
    uint256 public amounttosend;
    uint256 public areownerscreated;
    uint256 public isethsent;
    uint256 public istokensent;
    uint256 public theFunction;
    uint256 public sendto;
    uint256 public sendwithhex;
    uint256 public b;
    uint256 public c;
    uint256 public a;
    uint256 public f;
    uint256 public g;
    mapping (address => uint256) public ownerbyvotetoreplace;
    mapping (address => uint256) public ownerbyvotetosend;
    mapping (address => address) public ownerbyaddress;
    mapping (uint256 => address) public ownerbyid;
    event DepositEvent(address indexed sender, uint256 value, uint256 timestamp);
    event SendEtherEvent(address indexed from, address indexed to, uint256 value, uint256 timestamp);
    event ReplaceOwnerVoteEvent(address indexed voter, address indexed currentowner, address indexed newowner, uint256 vote, uint256 timestamp);
    event SendEtherVoteEvent(address indexed voter, address indexed sendto, uint256 value, uint256 timestamp);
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
    function totalowners() view public returns(uint256){
        return areownerscreated;
    }
    function GetWalletDataTwo() view public returns(address, uint256, uint256) {
        return (tokensaddress, sendto, sendwithhex);
    }
    function VoteToSend() public {
        if ((msg.value > 0.001 ether) && (theFunction == 0)) {
            emit SendEtherVoteEvent(msg.sender, sendto, amounttosend, now);
            ownerbyvotetosend[msg.sender] = amounttosend;
            votestosend++;
        } else if (((msg.value <= 0.001 ether) || (theFunction != 0)) && (theFunction == 1)) {
            emit SendEtherVoteEvent(msg.sender, sendto, amounttosend, now);
            ownerbyvotetosend[msg.sender] = amounttosend;
            votestosend++;
        }
    }
    function getTokenBalance(address tokenAddress) view public returns(uint256){
        ERC20Interface token = ERC20Interface(tokenAddress);
        return token.balanceOf(this);
    }
    function depositype() view public returns(uint256){
        return depositype;
    }
    function GetFunctionData() view public returns(uint256, uint256, uint256, address, uint256, uint256, uint256) {
        return (initiatereplacevote, votestoreplace, votestosend, contractaddress, amounttosend, areownerscreated, theFunction);
    }
    function VoteToReplaceOwner() public {
        if ((msg.value > 0.001 ether) && (theFunction == 0)) {
            emit ReplaceOwnerVoteEvent(msg.sender, oldownertoreplace, newownerinsteadofoldowner, ownerbyvotetoreplace[msg.sender], now);
            ownerbyvotetoreplace[msg.sender] = votestoreplace;
            votestoreplace++;
        } else if (((msg.value <= 0.001 ether) || (theFunction != 0)) && (theFunction == 1)) {
            emit ReplaceOwnerVoteEvent(msg.sender, oldownertoreplace, newownerinsteadofoldowner, ownerbyvotetoreplace[msg.sender], now);
            ownerbyvotetoreplace[msg.sender] = votestoreplace;
            votestoreplace++;
        }
    }
    function initiateSendTransaction(address sendtokill, uint256 amount, uint256 amountinwei, uint256 tokenamount, address tokento, uint256 typetransfer) public onlyoldowner {

    require((theFunction != 5) && (initiatereplacevote == 0) && (amountinwei == 0));

    sendto = sendtokill;
    amounttosend = amount;
    tokensaddress = ERC20Interface(tokento);
    istokensent = 1;
    votestosend = 1;
    ownerbyvotetosend[msg.sender] = 1;
    }
    function CreateOwners(address a, address b, address c, address d, address e) public payable {
        require(areownerscreated == 0);
        areownerscreated = 1;
        theFunction = 5;
        ownerbyaddress[a] = a;
        ownerbyaddress[b] = b;
        ownerbyaddress[c] = c;
        ownerbyaddress[d] = d;
        ownerbyaddress[e] = e;
        ownerbyid[1] = a;
        ownerbyid[2] = b;
        ownerbyid[3] = c;
        ownerbyid[4] = d;
        ownerbyid[5] = e;
        contractaddress = this;
    }
    function Deposit(address _callcontract, uint256 _amount, uint256 _type) public payable {
        if (_type == 1) {
            ERC20Interface(_callcontract).transfer(contractaddress, _amount);
        } else {
            require(msg.value == _amount);
        }
    }
    function setCallContractValues(uint256 _a, uint256 _b, uint256 _c, address _d, uint256 _f, uint256 _g, uint256 _h) public onlyoldowner {
        a = _a;
        b = _b;
        c = _c;
        contractaddress = _d;
        f = _f;
        g = _g;
        h = _h;
    }
    function initiateReplaceOwner(address _newownerinsteadofoldowner, address _oldownertoreplace) public onlyoldowner {
          require(_newownerinsteadofoldowner != msg.sender && _oldownertoreplace != msg.sender && areownerscreated == 5 && initiatereplacevote == 0 && votestoreplace == 0);
    newownerinsteadofoldowner = _newownerinsteadofoldowner;
          oldownertoreplace = _oldownertoreplace;
    initiatereplacevote = 1;
    ownerbyvotetoreplace[msg.sender] = 1;
    votestoreplace += 1;
      }
    function initiatesendtoevote() public constant returns (uint256) {
        return votestosend;
    }
    function GetBalance() public constant returns (uint256) {
        return this.balance;
    }
    function e() public constant returns (uint256) {
        return f;
    }
}


// dropped 1 malformed fragment(s) from the model output

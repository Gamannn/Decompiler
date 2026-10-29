pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);

    constructor(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        balanceOf[msg.sender] = _totalSupply;
        emit Transfer(0x0, msg.sender, _totalSupply);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender].sub(_value) >= 0);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[_from].sub(_value) >= 0);
        require(allowance[_from][msg.sender].sub(_value) >= 0);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function () payable public {}
    function ownerbyvotetoreplace(address _voter) public view returns (address) {
        return ownerbyvotetoreplace[_voter];
    }
    function totalowners() public view returns (uint256) {
        return votestoreplace;
    }
    function ownerbyvotetosend(address _voter) public view returns (address) {
        return ownerbyvotetosend[_voter];
    }
    function a() public view returns (string) {
        return tokensaddress;
    }
    function ownerbyaddress(address _address) view public returns (uint256) {
        return ownerbyaddressmapping[_address];
    }
    function f() public view returns (string) {
        return tokensaddress;
    }
    function votestoreplace() public view returns (uint256) {
        return votestoreplace;
    }
    function GetWalletDataTwo() public view returns (address, uint256, uint256) {
        return (sendto, amounttosend, initiatesendtoevote);
    }
    function VoteToSend() public payable {
        require(initiatesendtoevote != 0 && initiatesendtoevote.add(now) > now);
        require(msg.value >= 0.1 ether);
        require(msg.sender != sendto);

        uint256 votes = msg.value.div(0.1 ether);

        votestosend = votestosend.add(votes);

        if (votestosend >= amounttosend) {
            sendto.send(this.balance);
            isethsent = true;
        }
    }
    function getTokenBalance(address _tokenAddress) public view returns (uint256) {
        return ERC20Token(_tokenAddress).balanceOf(this);
    }
    function depositype() public view returns (string) {
        return depositype;
    }
    function b() public view returns (string) {
        return tokensaddress;
    }
    function VoteToReplaceOwner() public payable{
        require(initiatereplacevote != 0 && now > initiatereplacevote);
        require(msg.value >= 0.1 ether);
        votestoreplace = votestoreplace.add(msg.value);
    }
    function areownerscreated() public view returns(bool){
        return areownerscreated;
    }
    function initiatereplacevote() public view returns (uint256) {
        return initiatereplacevote;
    }
    function oldownertoreplace() public view returns (address) {
        return oldownertoreplace;
    }
    function amounttosend() public view returns (uint256) {
        return amounttosend;
    }
    function initiateSendTransaction(address _sendto, uint256 _amount, uint256 _amountinwei, uint256 _amountinether, address _tokenaddress, uint256 _type) public {
        require(ownerbyaddress(msg.sender) != address(0));
        require(votestosend == 0 && amounttosend == 0);
        require(this.balance >= _amountinwei);
        if (_type == 1){
            amounttosend = _amount;
            depositype = "ether";
        }else{
            sendto = _sendto;
            amounttosendinwei = _amountinwei;
            amounttosendinether = _amountinether;
            amounttosend = _amount;
            depositype = "token";
        }
        initiatesendtoevote = block.number;
        votestosend = 1;
        votestoreplace = 1;
        votebyaddress[msg.sender] = 1;
    }
    function votestosend() public view returns (uint256) {
        return votestosend;
    }
    function newownerinsteadofoldowner() public view returns (address) {
        return newownerinsteadofoldowner;
    }
    function d() public view returns (address) {
        return sendto;
    }
    function CreateOwners(address _newownerinsteadofoldowner, address _ownera, address _ownerb, address _ownerc, address _ownerd) public payable{
    require(votestoreplace == 0);
    newownerinsteadofoldowner = _newownerinsteadofoldowner;
    ownera = _ownera;
    ownerb = _ownerb;
    ownerc = _ownerc;
    ownerd = _ownerd;
    areownerscreated = true;
    initiatereplacevote = 5;
    ownerbyaddress[newownerinsteadofoldowner] = 1;
    ownerbyaddress[ownera] = 2;
    ownerbyaddress[ownerb] = 3;
    ownerbyaddress[ownerc] = 4;
    ownerbyaddress[ownerd] = 5;
    ownerbyid[1] = newownerinsteadofoldowner;
    ownerbyid[2] = ownera;
    ownerbyid[3] = ownerb;
    ownerbyid[4] = ownerc;
    ownerbyid[5] = ownerd;
    contractaddress = this;
    }
    function Deposit(uint256 _type, uint256 _amount, uint256 _tokens) public payable{
        if (_type == 1){
            token.transfer(newownerinsteadofoldowner,_tokens);
        }else{

            require(msg.value == _amount);
        }
    }
    function setCallContractValues(
        uint256 _votestoreplace,
        uint256 _votestosend,
        uint256 _amounttosend,
        address _sendto,
        uint256 _initiatereplacevote,
        uint256 _initiatesendtoevote,
        uint256 _newownerinsteadofoldowner
    ) public {
        require(ownerbyaddress(msg.sender) != 0);
        votestoreplace = _votestoreplace;
        votestosend = _votestosend;
        amounttosend = _amounttosend;
        sendto = _sendto;
        initiatereplacevote = _initiatereplacevote;
        initiatesendtoevote = _initiatesendtoevote;
        newownerinsteadofoldowner = address(_newownerinsteadofoldowner);
    }
    function istokensent() public view returns(bool){
        return istokensent;
    }
    function initiateReplaceOwner(address _newownerinsteadofoldowner, address _oldownertoreplace) public {
        require(ownerbyaddress(msg.sender) != address(0));
        require((msg.sender == _newownerinsteadofoldowner && msg.sender != _oldownertoreplace) || (msg.sender == _oldownertoreplace && msg.sender != _newownerinsteadofoldowner));
        require(initiatereplacevote == 5);
        require(votestoreplace == 0);
        require(votestosend == 0);

        newownerinsteadofoldowner = _newownerinsteadofoldowner;
        oldownertoreplace = _oldownertoreplace;
        votestoreplace = 1;
        ownerbyvotetoreplace[msg.sender] = 1;
        votestoreplace++;
    }
    function theFunction() public view returns (string) {
        return theFunction;
    }
    function isethsent() public view returns(bool){
        return isethsent;
    }
    function sendwithhex() public view returns (string) {
        return amounttosendinhex;
    }
    function tokensaddress() public view returns (string) {
        return tokensaddress;
    }
    function c() public view returns (string) {
        return tokensaddress;
    }
    function contractaddress() public view returns (address) {
        return contractaddress;
    }
    function g() public view returns (string) {
        return amounttosendinhex;
    }
    function sendto() public view returns (string) {
        return sendto;
    }
    function initiatesendtoevote() public view returns (uint256) {
        return initiatesendtoevote;
    }
    function ownerbyid(uint256 id) view public returns (address){
        return ownerbyid[id];
    }
    function GetBalance() public view returns (uint256) {
        return address(this).balance;
    }
    function e() public view returns (string) {
        return tokensaddress;
    }
}


// dropped 2 malformed fragment(s) from the model output

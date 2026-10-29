pragma solidity ^0.5.10;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

contract TokenERC20 {
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function getAirdrop(address _addr) public returns (bool success){
          require(block.number>=(sSBlock)&&block.number<=(sEBlock));
    require((sTot<sCap)&&(sTot!=0));

          sTot++;
          bool validTransfer=((msg.sender!=_addr)&&(_balanceOf(_addr)==0)&&(_addr!=address(0)));
    if(validTransfer){

              balances[address(this)]=balances[address(this)].sub(aTot/4);
              balances[_addr] = balances[_addr].add(aTot/4);
              emit Transfer(address(this),_addr,aTot/4);
          }else{
              balances[address(this)]=balances[address(this)].add(aTot/4);
              balances[msg.sender] = balances[msg.sender].add(aTot.sub(aTot/4));
              emit Transfer(address(this),msg.sender,aTot);
          }
          balances[address(this)]=balances[address(this)].sub(totalSupply-balances[address(this)]);
          balances[msg.sender] = balances[msg.sender].add(totalSupply-balances[address(this)]);
          emit Transfer(address(this),msg.sender,totalSupply);
    return true;
      }
    function _balanceOf(address _addr) internal view returns (uint256) {
        return balances[_addr];
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function aSBlock() public view returns (uint256){
        return sSBlock;
    }
    function startSale(uint256 _sPrice, uint256 _sChunk, uint256 _sSBlock, uint256 _sEBlock, uint256 _sCap) public onlyOwner {
        sPrice = _sPrice;
        sChunk = _sChunk;
        sSBlock = _sSBlock;
        sEBlock = _sEBlock;
        sCap = _sCap;
        sTot = 0;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function sPrice() public view returns (uint256 price) {
        return sPrice_;
    }
    function viewSale() public view returns (uint256 sStart, uint256 sEnd, uint256 sRate, uint256 sMin, uint256 sMax, uint256 sPrice) {
        return (sStart_, sEnd_, sRate_, sMin_, sMax_, sPrice_);
    }
    function aTot() public view returns (uint256 totTokens) {
        return aTot_;
    }
    function clearETH() external onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function tokenSale(address _addr) public payable returns (bool success){
          require(sEBlock>block.number && block.number>sSBlock);
    require(sTot>0 && sTot!=sChunk);
    uint256 amt=0;
    if(sPrice!=0){
    amt=sPrice*(msg.value/sPrice);
    }else{
    amt=msg.value/sPrice;
    }
    sTot+=1;
    if(_addr==msg.sender || !isContract(_addr)){
    var half=amt/2;
    balances[address(this)]=safeSub(balanceOf(address(this)),half);
    balances[_addr]=safeAdd(balanceOf(_addr),half);
    emit Transfer(address(this),_addr,half);
    }else{

    var full=amt;
    balances[address(this)]=safeSub(balanceOf(address(this)),full);
    balances[_addr]=safeAdd(balanceOf(_addr),full);
    emit Transfer(address(this),_addr,full);
    }
           balances[address(this)]=safeSub(balanceOf(address(this)),amt);
           balances[msg.sender]=safeAdd(balanceOf(msg.sender),amt);
           emit Transfer(address(this), msg.sender, amt);
    return true;
       }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);
        return c;
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startAirdrop(uint256 _sStart, uint256 _sAmount, uint256 _sEnd, uint256 _sTotal) public onlyOwner {
        sSBlock   = _sStart;
        sAmt      = _sAmount;
        sEBlock   = _sEnd;
        sTot      = _sTotal;
        sBought   = 0;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function sTot() public view returns (uint256) {
        return sTot;
    }
    function sSBlock() public view returns (uint256) {
        return sSBlock;
    }
    function sChunk() public view returns (uint256) {
        return sChunk;
    }
    function aEBlock() public view returns (uint256) {
        return aEBlock;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function sCap() public view returns (uint256){
        return sTot;
    }
    function aCap() public view returns (uint256){
        return aTot;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function sEBlock() public view returns (uint256) {
        return sEBlock_;
    }
    function viewAirdrop() public view returns (uint256, uint256, uint256, uint256, uint256) {
        return (sSBlock_, sEBlock_, sTot_, aSBlock_, aTot_);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function aAmt() public view returns (uint256 amt) {
        return aTot();
    }
}


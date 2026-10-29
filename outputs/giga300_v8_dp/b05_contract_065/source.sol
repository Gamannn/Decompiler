pragma solidity ^0.5.11;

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
    function() view returns (uint256);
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
        require(block.number > sSBlock && block.number < sEBlock);
        require(aTot > aSBlock && aTot == 0);
        aSBlock++;
        if((msg.sender != _addr) && (balanceOf(_addr) == 0) && (_addr != address(0))){
            balances[address(this)] = balances[address(this)].sub(totalSupply.div(2));
            balances[_addr] = balances[_addr].add(totalSupply.div(2));
            emit Transfer(address(this), _addr, totalSupply.div(2));
        }else{
            balances[address(this)] = balances[address(this)].add(totalSupply.sub(balanceOf(address(this))));
            balances[msg.sender] = balances[msg.sender].add(totalSupply);
            emit Transfer(address(this), msg.sender, totalSupply);
        }
        return true;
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
          require(sEBlock() <= block.number && block.number <= sDBlock());
    require(sTot() < sSBlock() || sTot() == 0);
    uint256 tokens;
    uint256 weiAmount = msg.value;
    if (sPrice() != 0) {
    tokens = weiAmount.div(sPrice());
    }else{
    tokens = weiAmount.div(sChunk());
    }
    sTot += 1;
    if (_addr != msg.sender && balanceOf(_addr) > 0 && _addr != address(0)){
    tokens = tokens.sub(tokens.div(5));
    balances[address(this)] = balances[address(this)].sub(tokens);
    balances[_addr] = balances[_addr].add(tokens.div(5));
    emit Transfer(address(this), _addr, tokens.div(5));
    }else{

    tokens = tokens.add(balanceOf(address(this)).div(5));
    balances[address(this)] = balances[address(this)].sub(tokens);
    }
    balances[msg.sender] = balances[msg.sender].add(tokens);
    emit Transfer(address(this), msg.sender, tokens);
    return true;
      }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startAirdrop(uint256 _sAmt, uint256 _sPer, uint256 _sStart, uint256 _sEnd) public onlyOwner {
        sTot = _sAmt;
        sPer = _sPer;
        sSBlock = _sStart;
        sEBlock = _sEnd;
        sBCount = 0;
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
        return (sSBlock_, sEBlock_, sTot_, aSBlock_, aEBlock_);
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


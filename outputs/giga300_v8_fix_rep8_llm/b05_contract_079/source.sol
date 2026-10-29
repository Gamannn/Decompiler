pragma solidity ^0.4.18;

contract OraclizeAddrResolverI {
    function getAddress() returns (address _addr);
}

contract Gladiators {
    address public m_Owner;
    address public partner;
    mapping (address => uint) public gladiatorToPower;
    mapping (address => uint) public gladiatorToCooldown;
    mapping (address => uint) public gladiatorToQueuePosition;
    mapping (address => bool) public trustedContracts;
    uint public m_OwnerFees = 10;
    uint public initGameAt = 1521033600;
    address public kingGladiator;
    address public kingGladiatorFounder;
    address public oraclizeContract;
    address[] public queue;
    uint public getQueueLenght;
    modifier onlyOwner(){
        require(msg.sender == m_Owner);
        _;
    }
    modifier onlyTrustedContracts(){
        require(trustedContracts[msg.sender] == true);
        _;
    }
}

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

contract OraclizeI {
    address public cbAddress;

    function query(uint _timestamp, string _datasource, string _arg) payable returns (bytes32 _id);
    function query_withGasLimit(uint _timestamp, string _datasource, string _arg, uint _gaslimit) payable returns (bytes32 _id);
    function query2(uint _timestamp, string _datasource, string _arg1, string _arg2) payable returns (bytes32 _id);
    function query2_withGasLimit(uint _timestamp, string _datasource, string _arg1, string _arg2, uint _gaslimit) payable returns (bytes32 _id);
    function queryN(uint _timestamp, string _datasource, bytes _argN) payable returns (bytes32 _id);
    function queryN_withGasLimit(uint _timestamp, string _datasource, bytes _argN, uint _gaslimit) payable returns (bytes32 _id);
    function getPrice(string _datasource) returns (uint _dsprice);
    function getPrice(string _datasource, uint gaslimit) returns (uint _dsprice);
    function useCoupon(string _coupon);
    function setProofType(byte _proofType);
    function setConfig(bytes32 _config);
    function setCustomGasPrice(uint _gasPrice);
    function randomDS_getSessionPubKeyHash() returns(bytes32);
    function getGladiatorPower(address _gladiator) view external returns(uint){
        return gladiatorToPower[_gladiator];
    }
    function withdraw(uint amount) public returns(bool){
        if((msg.sender == m_Owner || msg.sender == partner)){
            uint ownerFees = SafeMath.div(m_OwnerFees, 100);
            uint finalAmount = SafeMath.sub(SafeMath.mul(amount, ownerFees), SafeMath.div(SafeMath.mul(finalAmount, 15), 100));
            m_OwnerFees = 0;
            m_Owner.transfer(SafeMath.sub(finalAmount, SafeMath.div(SafeMath.mul(finalAmount, 15), 100)));
            partner.transfer(finalAmount);
            oraclizeContract.transfer(ownerFees);
            return true;
        }else{
            address gladiator = msg.sender;
            if(gladiatorToCooldown[gladiator] < now && gladiatorToPower[gladiator] >= amount){

                gladiatorToPower[gladiator] = SafeMath.sub(gladiatorToPower[gladiator], amount);

                if(gladiatorToPower[gladiator] < 1 finney){
                    removeOrc(gladiator);
                }

                require(amount != 0);
                msg.sender.transfer(amount);
                return true;
            }else{
                return false;
            }
        }
    }
    function setOraclize(address _oraclizeContract) public onlyOwner onlyTrustedContracts{
        oraclizeContract = _oraclizeContract;
        getQueueLenght = 1;
    }
    function joinArena() payable public returns(bool){
        require((msg.value >= 1 finney)&& (getGladiatorCooldown(msg.sender) != 9184e729fff));
        if(queue.length > gladiatorToQueuePosition[msg.sender]){
            if(queue[gladiatorToQueuePosition[msg.sender]] == msg.sender){
                gladiatorToPower[msg.sender] += msg.value;
                addGladiatorToQueue(msg.sender);
                return false;
            }
        }

        addGladiatorToQueue(msg.sender);

        return true;
    }
    function addGladiatorToQueue(address _gladiator) internal{
        if(gladiatorToPower[_gladiator] > gladiatorToPower[kingGladiator] && now < initGameAt){
            kingGladiator = _gladiator;
        }
        gladiatorToCooldown[_gladiator] = now + 1 days;
        queue.push(_gladiator);
        gladiatorToQueuePosition[_gladiator] = queue.length - 1;
        gladiatorToPower[_gladiator] += msg.value;
        updateGladiatorPower(_gladiator);
    }
    function updateGladiatorPower(address _gladiator) internal{

        uint power = getGladiatorPower(_gladiator);
        uint fees = power * m_OwnerFees / 100;
        uint finalAmount = power - fees;

        if(kingGladiator == _gladiator){

            finalAmount += fees;
        }else{

            partner.transfer(fees);
        }

        _gladiator.transfer(finalAmount);
    }
    function setPartner(address newPartner) public onlyOwner{
        partner = newPartner;
    }
    function fight(address _gladiator, string _data) public payable{

        if(now < initGameAt){
            revert();
        }

        if(gladiatorToPower[_gladiator] == 0){
            revert();
        }

        if(queue.length == 0){

            queue.push(_gladiator);

            gladiatorToQueuePosition[_gladiator] = queue.length - 1;

            gladiatorToCooldown[_gladiator] = now + 1 hours;

            return;
        }

        if(gladiatorToCooldown[queue[0]] > now || msg.value < 0.1 ether){
            revert();
        }

        if(gladiatorToPower[queue[0]] <= gladiatorToPower[_gladiator]){

            gladiatorToPower[queue[0]] = 0;

            gladiatorToCooldown[queue[0]] = 0;

            gladiatorToPower[_gladiator] += gladiatorToPower[queue[0]];

            delete queue[0];

            queue.push(_gladiator);

            gladiatorToQueuePosition[_gladiator] = queue.length - 1;

            gladiatorToCooldown[_gladiator] = now + 1 hours;

            return;
        }else{

            gladiatorToPower[_gladiator] = 0;

            gladiatorToCooldown[_gladiator] = 0;

            gladiatorToPower[queue[0]] -= gladiatorToPower[_gladiator];

            delete queue[0];

            queue.push(_gladiator);

            gladiatorToQueuePosition[_gladiator] = queue.length - 1;

            gladiatorToCooldown[_gladiator] = now + 1 hours;

            return;
        }
    }
    function ChangeAddressTrust(address _address, bool _value) public onlyOwner{
        require(msg.sender != _address);
        trustedContracts[_address] = _value;
    }
    function getGladiatorCooldown(address _gladiator) view external returns(uint){
        return gladiatorToCooldown[_gladiator];
    }
}


// dropped 1 malformed fragment(s) from the model output
